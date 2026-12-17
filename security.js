/* Resolve the exact installer report for the latest public release. */
(function () {
  "use strict";
  const api = "https://api.github.com/repos/sophiebou63-byte/BetterPad/releases/latest";
  const fallback = "https://github.com/sophiebou63-byte/BetterPad/releases/latest#virustotal";
  function getReport(release) {
    if (!release || release.draft || !Array.isArray(release.assets)) return null;
    const assets = release.assets.filter(a => a && a.state === "uploaded" &&
      typeof a.name === "string" && /^BetterPad-[A-Za-z0-9][A-Za-z0-9._+\-]*-Setup\.exe$/i.test(a.name) &&
      typeof a.digest === "string" && /^sha256:[a-f0-9]{64}$/.test(a.digest));
    if (assets.length !== 1) return null;
    const hash = assets[0].digest.slice(7);
    const body = typeof release.body === "string" ? release.body : "";
    const block = body.match(/<!-- betterpad-virustotal:start -->[\s\S]*?<!-- betterpad-virustotal:end -->/);
    if (!block || !block[0].includes("<!-- betterpad-virustotal:" + hash + ":complete -->")) return null;
    const counts = block[0].match(/\*\*(\d+) malicious \/ malveillant · (\d+) suspicious \/ suspect\*\* among \/ sur (\d+) reporting engines/);
    const totals = counts ? counts.slice(1).map(Number) : null;
    if (!totals || totals.some(n => !Number.isSafeInteger(n) || n < 0) || totals[2] <= 0 ||
        totals[0] + totals[1] > totals[2]) return null;
    return {
      url: "https://www.virustotal.com/gui/file/" + hash,
      malicious: totals[0], suspicious: totals[1], engines: totals[2]
    };
  }
  if (typeof module === "object" && module.exports) {
    module.exports = getReport;
    return;
  }
  const redirect = document.querySelector("[data-vt-redirect]");
  const banner = document.querySelector("[data-vt-banner]");
  if (!redirect && !banner) return;
  const french = document.documentElement.lang === "fr" || new URLSearchParams(location.search).get("lang") === "fr";
  if (redirect && french) {
    document.documentElement.lang = "fr";
    redirect.querySelector("h1").textContent = "Ouverture du rapport VirusTotal…";
    redirect.querySelector("p").textContent = "Vérification de la dernière version de BetterPad.";
    redirect.querySelector("a").textContent = "Consulter la release GitHub";
  }
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), 5000);
  fetch(api, { headers: { Accept: "application/vnd.github+json" }, signal: controller.signal, cache: "no-cache" })
    .then(res => { if (!res.ok) throw Error("Release unavailable"); return res.json(); })
    .then(release => {
      const report = getReport(release);
      if (redirect) {
        location.replace(report ? report.url : fallback);
      } else if (banner && report) {
        banner.href = report.url;
        const result = banner.querySelector("[data-vt-status]");
        const warning = report.malicious > 0 || report.suspicious > 0;
        banner.dataset.vtResult = warning ? "warning" : "confirmed";
        result.textContent = french
          ? report.malicious + " malveillant(s) · " + report.suspicious + " suspect(s) · " + report.engines + " moteurs"
          : report.malicious + " malicious · " + report.suspicious + " suspicious · " + report.engines + " engines";
      } else if (banner) {
        banner.querySelector("[data-vt-status]").textContent = french
          ? "Rapport en attente ou indisponible · voir la release"
          : "Report pending or unavailable · view release";
      }
    })
    .catch(() => { if (redirect) location.replace(fallback); })
    .finally(() => clearTimeout(timer));
})();
