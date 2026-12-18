"""Submit only the public BetterPad setup executable. Never execute it."""
import argparse
import datetime
import hashlib
import json
import os
import pathlib
import re
import subprocess
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request

REPO = "sophiebou63-byte/BetterPad"
GH = "https://api.github.com/repos/" + REPO
VT = "https://www.virustotal.com/api/v3"
BEGIN = "<!-- betterpad-virustotal:start -->"
END = "<!-- betterpad-virustotal:end -->"
BLOCK = re.compile(re.escape(BEGIN) + r".*?" + re.escape(END), re.S)
SETUP = re.compile(r"BetterPad-[A-Za-z0-9][A-Za-z0-9._+\-]*-Setup\.exe", re.I)


def github(path, token, body=None):
    req = urllib.request.Request(
        GH + path,
        data=None if body is None else json.dumps(body).encode(),
        headers={"Authorization": "Bearer " + token,
                 "Accept": "application/vnd.github+json",
                 "X-GitHub-Api-Version": "2022-11-28",
                 "Content-Type": "application/json"},
        method="GET" if body is None else "PATCH",
    )
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.load(response)


def select_asset(release):
    if release.get("draft"):
        raise ValueError("Draft release is not eligible.")
    assets = [a for a in release.get("assets", [])
              if a.get("state") == "uploaded" and SETUP.fullmatch(a.get("name", ""))]
    if not assets:
        return None
    if len(assets) != 1:
        raise ValueError("Ambiguous installer: expected exactly one matching Setup.exe.")
    asset = assets[0]
    digest = asset.get("digest") or ""
    if not re.fullmatch(r"sha256:[a-f0-9]{64}", digest):
        raise ValueError("GitHub has not provided a valid SHA-256 digest.")
    if not 0 < asset["size"] <= 650_000_000:
        raise ValueError("Installer is outside the VirusTotal size limit.")
    expected = ("https://github.com/" + REPO + "/releases/download/"
                + urllib.parse.quote(release["tag_name"], safe="") + "/"
                + urllib.parse.quote(asset["name"], safe=""))
    if asset.get("browser_download_url") != expected:
        raise ValueError("Unexpected installer URL.")
    return asset, digest[7:]


def vt_get(path, key):
    # Allow missing files, respect the public API rate limit and retry throttling.
    for attempt in range(3):
        try:
            req = urllib.request.Request(VT + path, headers={"x-apikey": key})
            with urllib.request.urlopen(req, timeout=40) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return None
            if error.code in (429, 500, 502, 503, 504) and attempt < 2:
                time.sleep(65)
            else:
                raise RuntimeError(f"VirusTotal request failed (HTTP {error.code}).") from None


def download(asset, digest, path):
    sha = hashlib.sha256()
    size = 0
    with urllib.request.urlopen(asset["browser_download_url"], timeout=120) as response, path.open("wb") as out:
        while chunk := response.read(1024 * 1024):
            size += len(chunk)
            if size > asset["size"]:
                raise ValueError("Installer size mismatch.")
            sha.update(chunk)
            out.write(chunk)
    if size != asset["size"] or sha.hexdigest() != digest:
        raise ValueError("Installer digest mismatch. Nothing was submitted.")


def upload(asset, digest, key):
    with tempfile.TemporaryDirectory() as temp:
        path = pathlib.Path(temp) / asset["name"]
        download(asset, digest, path)
        url = VT + "/files"
        if asset["size"] > 32_000_000:
            time.sleep(17)
            result = vt_get("/files/upload_url", key)
            url = result["data"]
        parsed = urllib.parse.urlparse(url)
        if parsed.scheme != "https" or not parsed.hostname or not (
            parsed.hostname == "virustotal.com" or parsed.hostname.endswith(".virustotal.com")
        ) or parsed.username or parsed.password or parsed.port not in (None, 443):
            raise ValueError("Unexpected VirusTotal upload URL.")
        time.sleep(17)
        # Pass the API header via stdin, not via a process argument or logs.
        result = subprocess.run(
            ["curl", "--silent", "--show-error", "--fail", "--max-time", "180",
             "--proto", "=https", "--header", "@-", "--form", f"file=@{path}", url],
            input="x-apikey: " + key + "\n", text=True, capture_output=True, check=False,
        )
        if result.returncode:
            raise RuntimeError("VirusTotal upload failed.")
        data = json.loads(result.stdout)["data"]
        print("Installer submitted successfully. Waiting for report.")
        return data["id"]


def read_stats(report, digest):
    if report is None:
        return None
    data = report.get("data", {})
    attributes = data.get("attributes", {})
    if data.get("id") != digest or attributes.get("sha256") != digest:
        raise ValueError("VirusTotal returned a different file.")
    stats = attributes.get("last_analysis_stats")
    stamp = attributes.get("last_analysis_date")
    if not stats or not stamp:
        return None
    keys = ("malicious", "suspicious", "harmless", "undetected")
    counts = [stats.get(k, 0) for k in keys]
    if not all(type(n) is int and n >= 0 for n in counts) or not sum(counts):
        return None
    return counts[0], counts[1], sum(counts), datetime.datetime.fromtimestamp(
        stamp, datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def block(asset, digest, stats=None):
    link = f"https://www.virustotal.com/gui/file/{digest}"
    state = "complete" if stats else "pending"
    if stats:
        bad, suspect, total, stamp = stats
        detail = (f"**{bad} malicious / malveillant · {suspect} suspicious / suspect** "
                  f"among / sur {total} reporting engines / moteurs ayant rendu un verdict.  \n"
                  f"Analysis / Analyse: {stamp}.")
    else:
        detail = "Report not yet confirmed / Rapport pas encore confirmé."
    return (f"{BEGIN}\n## VirusTotal\n"
            f"**Installer / Installateur:** `{asset['name']}`  \n"
            f"SHA-256: `{digest}`  \n"
            f"{detail}  \n"
            f"[View full report / Voir le rapport complet]({link})\n\n"
            "This report covers the official Setup.exe for this release, identified by its SHA-256 hash. / "
            "Ce rapport concerne l’installateur officiel de cette version, identifié par son empreinte SHA-256.\n"
            f"<!-- betterpad-virustotal:{digest}:{state} -->\n{END}")


def replace_block(body, content):
    body = body or ""
    if BEGIN in body or END in body:
        if body.count(BEGIN) != 1 or body.count(END) != 1 or not BLOCK.search(body):
            raise ValueError("Existing report markers are inconsistent. No release notes changed.")
        return BLOCK.sub(lambda _: content, body, count=1)
    return body + ("\n\n" if body else "") + content + "\n"


def publish(release_id, asset, digest, stats, token):
    path = f"/releases/{release_id}"
    fresh = github(path, token)
    current = select_asset(fresh)
    if not current or current[0]["id"] != asset["id"] or current[1] != digest:
        raise RuntimeError("Release asset changed during the scan. No report published.")
    body = fresh.get("body") or ""
    if stats is None and f"<!-- betterpad-virustotal:{digest}:complete -->" in body:
        return
    new_body = replace_block(body, block(asset, digest, stats))
    if new_body != body:
        github(path, token, {"body": new_body})


def run(check_only):
    token = os.environ.get("GH_TOKEN")
    key = os.environ.get("VT_API_KEY")
    if not token or not key:
        raise RuntimeError("GH_TOKEN or VT_API_KEY is missing.")
    event_name = os.environ.get("GITHUB_EVENT_NAME", "")
    event_file = os.environ.get("GITHUB_EVENT_PATH")
    event = json.loads(pathlib.Path(event_file).read_text()) if event_file else {}
    if event_name == "release":
        release = github(f"/releases/{int(event['release']['id'])}", token)
    else:
        release = github("/releases/latest", token)
    found = select_asset(release)
    if not found:
        print("No matching published Setup.exe yet. Scheduled check will retry.")
        return
    asset, digest = found
    if event_name == "schedule" and f"<!-- betterpad-virustotal:{digest}:complete -->" in (release.get("body") or ""):
        print("Current installer already has a confirmed report.")
        return
    print(f"Checking {asset['name']} from {release['tag_name']}. SHA-256: {digest}")
    if not check_only:
        publish(release["id"], asset, digest, None, token)
    report = vt_get("/files/" + digest, key)
    stats = read_stats(report, digest)
    if report is None:
        analysis_id = upload(asset, digest, key)
        for _ in range(5):
            time.sleep(35)
            analysis = vt_get("/analyses/" + urllib.parse.quote(analysis_id, safe=""), key)
            if analysis and analysis.get("data", {}).get("attributes", {}).get("status") == "completed":
                time.sleep(17)
                stats = read_stats(vt_get("/files/" + digest, key), digest)
                break
    if stats:
        print(f"Report confirmed: {stats[0]} malicious, {stats[1]} suspicious, {stats[2]} reporting engines.")
    else:
        print("Report pending; the next scheduled check will retry.")
    if not check_only:
        publish(release["id"], asset, digest, stats, token)


def self_test():
    from unittest.mock import patch
    digest = "a" * 64
    name = "BetterPad-0.46.0-Setup.exe"
    asset = {"id": 8, "state": "uploaded", "name": name, "size": 73_042_835,
             "digest": "sha256:" + digest,
             "browser_download_url": f"https://github.com/{REPO}/releases/download/v0.46.0/{name}"}
    release = {"id": 1, "tag_name": "v0.46.0", "body": "Existing notes\n",
               "assets": [asset, {"state": "uploaded", "name": "BetterPad-0.46.0-portable.zip"}]}
    assert select_asset(release) == (asset, digest)
    assert select_asset(dict(release, assets=release["assets"][1:])) is None
    stats = read_stats({"data": {"id": digest, "attributes": {"sha256": digest,
        "last_analysis_stats": {"harmless": 4, "undetected": 60, "suspicious": 1, "malicious": 2, "timeout": 1},
        "last_analysis_date": 1800000000}}}, digest)
    assert stats[:3] == (2, 1, 67)
    pending = block(asset, digest)
    complete = block(asset, digest, stats)
    original = release["body"]
    first = replace_block(original, pending)
    second = replace_block(first, complete)
    assert second.startswith(original) and second.count(BEGIN) == 1
    assert replace_block(second, complete) == second
    assert "2 malicious" in second and "portable.zip" not in second
    assert read_stats(None, digest) is None
    with patch(__name__ + ".github", side_effect=[release, {}]) as mocked:
        publish(1, asset, digest, stats, "test")
        assert mocked.call_args.args[2]["body"] == replace_block(original, complete)
    with patch(__name__ + ".github", return_value=dict(release, assets=[])) as mocked:
        try:
            publish(1, asset, digest, stats, "test")
        except RuntimeError:
            pass
        else:
            raise AssertionError("Asset replacement was not rejected.")
        assert mocked.call_count == 1
    print("Self-tests passed: EXE selection, hash binding, pending/report rendering, idempotency, and safe release update.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    else:
        run(args.check_only)
