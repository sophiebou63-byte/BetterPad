<p align="center">
  <img src="assets/banner.png" alt="BetterPad: your soundboard, your apps, your voice" width="100%">
</p>

<h1 align="center">BetterPad — Free Soundboard for Discord &amp; Windows</h1>

<p align="center"><b>Play sounds, mix app audio and capture moments using your usual microphone.</b></p>

<p align="center">
  <b>BetterPad 0.94.0</b> · <a href="https://github.com/sophiebou63-byte/BetterPad/blob/main/EXTENSIONS.md">Explore extensions</a><br>
  <a href="https://github.com/sophiebou63-byte/BetterPad/releases/latest"><img alt="Download for Windows" src="https://img.shields.io/badge/Download%20for%20Windows-00C795?style=for-the-badge"></a>
</p>

<p align="center">
  <a href="https://github.com/sophiebou63-byte/BetterPad/releases/download/v0.94.0/BetterPad-0.94.0-Setup.exe"><img alt="Direct download: installer" src="https://img.shields.io/badge/⬇_Installer-.exe_%C2%B7_70_MB-1F6FEB"></a>
  <a href="https://github.com/sophiebou63-byte/BetterPad/releases/download/v0.94.0/BetterPad-0.94.0-portable.zip"><img alt="Direct download: portable version" src="https://img.shields.io/badge/⬇_Portable_version-.zip_%C2%B7_65_MB-1F6FEB"></a>
  <br><sub>These two buttons start the download right away.</sub>
  <br><br><a href="https://sophiebou63-byte.github.io/BetterPad/verify.html"><img alt="VirusTotal: view the latest installer antivirus report" src="https://img.shields.io/badge/VirusTotal-View%20scan%20report-177D87?style=for-the-badge&logo=virustotal&logoColor=white&labelColor=15283C"></a>
  <br><br><sub>Previous versions, still available: <a href="https://github.com/sophiebou63-byte/BetterPad/releases/tag/v0.93.0">0.93.0</a> · <a href="https://github.com/sophiebou63-byte/BetterPad/releases/tag/v0.89.0">0.89.0</a> · <a href="https://github.com/sophiebou63-byte/BetterPad/releases/tag/v0.81.0">0.81.0</a> · <a href="https://github.com/sophiebou63-byte/BetterPad/releases/tag/v0.50.0">0.50.0</a> · <a href="https://github.com/sophiebou63-byte/BetterPad/releases/tag/v0.46.0">0.46.0 (without extensions)</a></sub>
</p>

<p align="center">
  <a href="https://sophiebou63-byte.github.io/BetterPad/">Website</a> · <a href="README.fr.md">🇫🇷 Version française</a> · <a href="#ready-in-4-steps">Quick start</a> · <a href="#-under-construction-and-in-testing">🚧 Development and testing</a> · <a href="#faq">FAQ</a>
</p>

<p align="center"><sub>BetterPad is a side project I'm sharing after losing my job. If you enjoy it and want to help, a small coffee is always appreciated: <a href="https://paypal.me/SophieBoubou">paypal.me/SophieBoubou</a> 💛</sub></p>

<p align="center"><img src="assets/screenshots/en/home.png" alt="The BetterPad home page: sounds, tools and mixer" width="100%"></p>
<p align="center"><sub>The home page, with your app mixer on the right.</sub></p>

- 🎵 **Your sounds in your mic.** Friends hear them on Discord, VRChat, in games and calls.
- 🔌 **No virtual cable.** Keep your own mic: nothing to change in Discord.
- 🎮 **Made to use in game.** A small bar, hotkeys and instant replay one click away.
- ✂️ **A real editor.** Cut, layer and stream a part without leaving the app.

**Windows 10 or 11, 64-bit.** Free for everyone, streamers included. No account, no ads.
**Early access:** some bugs remain, and some mics may not be compatible. [Tell me what you find](https://github.com/sophiebou63-byte/BetterPad/issues/new/choose).


<p align="center"><a href="EXTENSIONS.md"><img src="assets/banner-extensions-en.png" alt="Extensions: add only what you need. See the extensions" width="100%"></a></p>

## 🆕 New in 0.94.0

⚠️ **Not everything has been tested on real devices.** The pad was tested in a simulated browser, not on a real phone, and the voice effects haven't been tried with a real microphone in a call. If something goes wrong, [tell me](https://github.com/sophiebou63-byte/BetterPad/issues/new/choose): version [0.93.0](https://github.com/sophiebou63-byte/BetterPad/releases/tag/v0.93.0) is still available.

- 🌐 **Browser, the new official extension**: the web above your game, without the ads, even inside YouTube videos.
- ⬇️ **The Browser + Download duo**: one click on a video, and its audio lands in BetterPad without leaving the game.
- ⌨️ **Shortcut already used**: BetterPad says by what, and offers to replace it.
- 📁 **Folder linked to a missing network**: it no longer freezes BetterPad.
- 🔧 **Fix**: a refused shortcut no longer stops the other settings from being saved.

**Already new in 0.93.0:**

- 📱 **A much lighter pad**: in a browser slowed down to act like a phone, the page goes from 97% to under 4% of the processor while sounds play.
- 🗑️ **“Delete everything”** everywhere, even the original file, always through the Windows Recycle Bin. Plus “Delete the folder and its sounds…”.
- 🧹 **Files no sound uses any more**: you can finally see them, and you decide.
- 🛟 **PC switched off suddenly**: an interrupted deletion or recording is recovered at the next start.
- 🎮 **Gaming bar**: source of the last moments, button order and voice protection, without going back to the desktop.
- 🔧 **Fixes**: a crash when playing a clip, one shared pause for both players, and a memory leak in gaming mode.

<details>
<summary>New in 0.89.0</summary>

- 📱 **Pad on several devices**: changes to different buttons are combined, and you're told when two devices change or move the same button.
- 📶 **Offline**: a change is kept on the phone and sent when it reconnects.
- ✋ **Gestures and confirmation**: gestures work in mini-folders too, and with “Ask to confirm” nothing is sent before you agree, whatever the gesture.
- ⏹️ **“Stop everything”** also stops sequences and taps still waiting.
- 🧭 **Left menu**: right-click it to choose what it shows. Folders always stay visible.
- ✂️ **Editor**: “Replace the sound without keeping a backup”, and an undo history limited to 768 MB.
- 🧩 **Extensions**: isolated extensions are more reliable, updates keep your choices, and the creator kit 4.13.3 has a template per use.

</details>

<details>
<summary>New in 0.81.0</summary>

- 🎚️ **“Mic / Windows” in every mixer**: set what goes into the mic, or each app's real volume on your PC.
- 🗣️ **Effects on your voice**: robot, echo, radio, deep or high voice (new engine to install).
- 🎙️ **Voice tab**: volume, level, effects, saved settings and voice priority, all in one place.
- ⚡ **Sequences with no coding** on the pad: several sounds, actions, effects and pauses in one tap.
- 📱 **The pad**: “Mixing desk” (with its settings) and “My voice” pages, “fader” and effect buttons, confirm with a double tap.
- 🤖 **Automations**: “when… then…”, with Windows events and “if / otherwise” conditions.
- 🕒 **In the background**: BetterPad stays next to the clock when you close the window.
- 🎮 **Gaming mode**: choose the bar's buttons, and everything resizes.

</details>

<details>
<summary>Everything new since 0.50.0</summary>

**Mixing and voice**
- **Voice tab**: your voice volume with its live level, a mute button, the effects and their amount, your saved voice settings and voice priority.
- **“Mic / Windows” in every mixer** (app, gaming mode, pad): “Windows” sets each app's real volume on your PC, like the Windows volume mixer.
- **Effects on your voice**: robot, echo, radio, deep voice, high voice, with an amount. Set it in Mix › Effect on my voice. They need the new engine (Settings › Mic and output › Install the engine). Your voice goes back to normal as soon as BetterPad stops.
- **“Just for me” listening**: a sound can play only in your headset, or on the output you choose, without going into the mic.

**Pad (phone and tablet)**
- **Full-screen mixing desk**, and **“fader” buttons** to place between your buttons, at the size you want.
- **New page types**: “Mixing desk” (the mixer with its settings panel: volume sent to the mic, auto gain, priorities, effect, start/stop streaming) and “My voice and its effects”.
- **Voice effect buttons**: one tap turns the effect on, a second turns it off.
- **“Sequence” buttons, no coding**: one tap plays several sounds, actions, effects and pauses in a row. Steps are picked from lists.
- **“Ask to confirm”** on a button: you have to tap it twice. Handy for “Stop everything”.
- Extensions can have **their own pages and buttons** on the pad.

**Gaming mode**
- **Choose the bar's buttons** with a right-click, extension buttons included.
- A bar button opens the **effects on your voice**.
- Resizable bar (even as a column), panel that grows wider and taller from its edges, mixer in its own window that scales as a whole, floating playback bar.

**Automations** (Settings › Automations)
- “When… then…”: when a sound starts or ends, when streaming or recording starts, when a **Windows event** happens (headset plugged in, game started or closed, a set time, being away, a file arriving in a folder…) or when an extension says so.
- Then: play a sound, set a volume with a fade, wait, mute an app, change the voice effect, run an extension action… with **“if / otherwise”** conditions.

**Editor**
- **Sounds longer than 10 minutes**, played without loading everything into memory.
- When saving, **choose the folder**. A folder linked to your PC also gets the file.

**In the background**
- Closing the window keeps **BetterPad next to the clock**: sounds, shortcuts, the pad and automations keep going. Right-click the icon › Quit to close it, even when the window is minimized (Settings › Startup).
- “Last moments” use **half the memory** (10 minutes: 115 MB instead of 230 MB).

**Extensions**
- Much more is possible: pages, buttons that show a state, pad, gaming bar, automations, mixer, live sound, gestures on the pad, and **long tasks** shown at the bottom right with their progress and a button to stop them.
- Non-official extensions run on their own: if one crashes, BetterPad keeps going. An extension update that doesn't start goes back to the previous version.
- **The extension creator kit is available.**
- **Local API v2**: one key per program (read-only possible), live events, mixer, automations, and “import a link” with the Download extension.

**Fixes**
- “Replace” in the editor also works for your recordings stored outside the library. If a save fails, a window says so clearly.
- Gaming mode: “Last moments” no longer makes two files when you pick the length and then click the button.

</details>

## 🌐 Official extensions

Click a name to download it.

| Extension (click to download) | What it does | Size |
| --- | --- | --- |
| 🌐 **[Browser 2.2.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-navigateur-2.2.0.betterpad)** | The web above your game, without ads or trackers. Needs BetterPad 0.94.0. | 9.3 MB |
| ⬇️ **[Download 1.1.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-telechargement-1.1.0.betterpad)** | A video's audio (YouTube, X, TikTok…) as an MP3, straight into a BetterPad folder. | 130 MB |
| 🎵 **[Music player 1.0.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-lecteur-musique-1.0.0.betterpad)** | Play/pause, next, previous for Spotify, Deezer, YouTube Music… with no account. | 7 KB |
| ✨ **[Studio effects 1.0.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-effets-studio-1.0.0.betterpad)** | Eight editor effects: Radio, Phone, Robot, Megaphone, Echo… | 9 KB |

<p align="center"><img alt="The Browser, its shield and the Download window, in gaming mode colors" src="assets/screenshots/en/browser.png" width="100%"></p>

### 🌐 + ⬇️ Browser and Download: the duo

**You're watching a video above your game, without the ads. Like a sound? One click, and its audio is in BetterPad, ready to play into your mic.** You never left the game.

1. Open the Browser from the gaming bar, the pad or a shortcut.
2. On a video (YouTube, X, TikTok…), click the arrow next to the shield and pick the folder.
3. The percentage shows up. At the end, “Listen” plays the sound just for you.

- 🛡️ **Blocks ads, even inside YouTube videos**, and trackers from the start, thanks to uBlock Origin Lite.
- 🔒 **Careful by default**: secure connection first, microphone, camera and location asked every time, a warning before downloading a program, private window.
- 🎮 **Made for gaming**: opacity, compact mode, clicks that go through to the game, gaming mode colors.
- 🧩 **Each one also works alone.** Together, they talk to each other on their own: nothing to set up.

👉 **[Browser 2.2.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-navigateur-2.2.0.betterpad)** (9.3 MB) + **[Download 1.1.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/v0.94.0/BetterPad-extension-telechargement-1.1.0.betterpad)** (130 MB) · [how to use them](EXTENSIONS.md)

> **Good to know.** The Browser needs BetterPad 0.94.0. YouTube and Twitch often change their ads: some may get through, mostly on Twitch. The window stays in front of a windowed or borderless game, not exclusive fullscreen. Everything was tried with real videos, but not in a real game yet: [tell me](https://github.com/sophiebou63-byte/BetterPad/issues/new/choose) what you find. Only import what you have the right to use.

### The others: Download on its own, Music player and Studio effects

A video's audio (YouTube, X, TikTok…) as an MP3, straight into a BetterPad folder, from the app or by right-click in Chrome, Brave or Edge. Drop the file into BetterPad to install it. Only import what you have the right to use.

**Music player** controls Spotify, Deezer, YouTube Music… from BetterPad, and **Studio effects** adds eight effects to the editor (Radio, Phone, Robot…). All the other extensions are showcases of what an extension can do.

👉 **[Download the Download extension 1.1.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/v0.94.0/BetterPad-extension-telechargement-1.1.0.betterpad)** (130 MB) · **[Music player, Studio effects, the showcases and the creator kit](https://github.com/sophiebou63-byte/BetterPad/releases/tag/extensions)** · [how to use them](EXTENSIONS.md)

## 🚧 Under construction and in testing

**[Next update](https://github.com/sophiebou63-byte/BetterPad/discussions/1)**

- 🧰 A task queue for extensions' long jobs (downloads, conversions), with their progress.
- 🧩 Extension widgets to place on the pad.
- 🧪 More testing on the pad and on extensions that talk to other software (OBS, Streamer.bot, Twitch).

**[Optional extensions](EXTENSIONS.md)** · The [extension creator kit](EXTENSIONS.md#build-your-own-extensions) and its documentation are available.

I’m also exploring an RVC voice changer with custom voices.

👀 **Don't miss a thing**: click **Watch**, then **Custom → Releases** at the top of this page, and add a ⭐ if you like the project. Got an idea or a wish? [Tell me in the discussions](https://github.com/sophiebou63-byte/BetterPad/discussions).

## Ready in 4 steps

1. **Install** BetterPad with the `Setup.exe` file from the [latest release](https://github.com/sophiebou63-byte/BetterPad/releases/latest). No admin rights needed.
2. **Choose your mic**, the one you already use in Discord or your game.
3. **Install the engine** on that mic. Windows asks for administrator approval and audio cuts out for a moment. No reboot.
4. **Drop a sound** into the window and click ▶. In Discord, keep your usual mic.

<p align="center"><img src="assets/screenshots/en/setup.png" alt="The window that sets up your mic on first launch" width="560"></p>

To send Spotify, your game or a video too: open the **Mixer** tab, switch on the apps you want, then **Start streaming**.

## What you can do

### 🎮 Gaming mode: everything at hand while you play

<p align="center"><img src="assets/screenshots/en/gaming.png" alt="The in-game bar, the sound panel and the editor" width="100%"></p>

A bar sits in front of your game: instant replay, recording, streaming, play and stop. Clicking it doesn't take you out of the game. Open the panel to find a sound or a clip, and the mixer to set each app. You can shrink the bar, the editor and the mixer when you need room.

Something funny just happened? Save it, open it in the editor, pick the part and **stream it into your mic without saving a file**. Not worth keeping? Delete it from the same window.

<sub>Works with windowed and borderless games. In exclusive fullscreen, Windows hides the bar. BetterPad doesn't inject anything into your games.</sub>

<p align="center"><img alt="The game bar and the sound panel" src="assets/gallery/en/BP-Gaming-EN.gif" width="70%"></p>

### 🎚️ A mixer for your apps

<p align="center"><img src="assets/screenshots/en/mixer.png" alt="The mixer: one strip per source" width="100%"></p>

Your voice, your sounds and each app get their own volume, level and mute button. Muting an app for your friends doesn't mute it for you. Music can lower by itself when you talk.

<table><tr><td width="50%"><img alt="Raising an app in the mixer" src="assets/gallery/en/BP-Mix-EN.gif"></td><td width="50%"><img alt="Setting the mixer from the phone" src="assets/gallery/en/BP-DuoMix-EN.gif"></td></tr></table>

### ✂️ A multitrack editor

<p align="center"><img src="assets/screenshots/en/editor.png" alt="The editor, with three layered tracks" width="100%"></p>

Layer up to 8 tracks, trim a sound by dragging its edge, cut, move and add fades. The editor snaps to the edge of BetterPad: drag a sound from one window to the other.

<p align="center"><img src="assets/screenshots/en/together.png" alt="BetterPad and its editor, side by side" width="100%"></p>

<p align="center"><img alt="A three-track edit" src="assets/gallery/en/BP-Studio-EN.gif" width="70%"></p>

### 📱 Your phone as a remote, and a studio

<p align="center"><img src="assets/screenshots/en/pad.png" alt="The pad and the studio on a phone" width="100%"></p>

Scan the QR code and the pad opens in your phone's or tablet's browser. The Studio tab edits your sounds with your finger, on several tracks.

<table><tr><td width="50%"><img alt="Playing a sound from the phone" src="assets/gallery/en/BP-Pad-EN.gif"></td><td width="50%"><img alt="The phone and the PC together" src="assets/gallery/en/BP-DuoPlay-EN.gif"></td></tr></table>

<table><tr><td width="50%"><img alt="Placing and resizing buttons" src="assets/gallery/en/BP-Layout-EN.gif"></td><td width="50%"><img alt="Pad profiles for every night" src="assets/gallery/en/BP-Profiles-EN.gif"></td></tr></table>

<table><tr><td width="50%"><img alt="Favorites join a page on their own" src="assets/gallery/en/BP-AutoPage-EN.gif"></td><td width="50%"><img alt="Mini folders on the pad" src="assets/gallery/en/BP-Folders-EN.gif"></td></tr></table>

<table><tr><td width="50%"><img alt="Preview a part on the phone before streaming it" src="assets/gallery/en/BP-Pocket-EN.gif"></td><td width="50%"><img alt="Streaming a clip from the phone" src="assets/gallery/en/BP-DuoStudio-EN.gif"></td></tr></table>

### 🎯 Clips, without creating files

<p align="center"><img src="assets/screenshots/en/clips.png" alt="A sound's clips, and their buttons above the list" width="100%"></p>

Keep a part as a clip, with its own loop, hotkey and button. Your original file doesn't change. Manage your clips from the app, the editor, gaming mode and the pad.

<p align="center"><img alt="A clip replayed with one key" src="assets/gallery/en/BP-Clips-EN.gif" width="70%"></p>

### 📁 Folders linked to your PC

<p align="center"><img src="assets/screenshots/en/folders.png" alt="Choosing which folders to show" width="100%"></p>

Link a BetterPad folder to a folder on your PC. When new sounds land there, BetterPad offers them: add them all, choose one by one, or have them added automatically.

### And also

| | |
| --- | --- |
| ⏪ **Instant replay** | Save what just happened, up to 10 minutes back. |
| ⌨️ **Hotkeys** | One per sound or clip, even in game and minimized. |
| 🔴 **Recording** | Sound from the PC, chosen apps and the mic. |
| 🎙️ **Several mics** | Switch between them in one click, even while streaming. |
| 🛡️ **Voice protection** | Mutes your mic in an app while chosen sounds play. |
| 🎨 **Make it yours** | Two interfaces, light or dark, in any color you like. In English and French. |
| 🔍 **Built-in help** | An illustrated guide, and a magnifier that explains every button. |
| 🤖 **Automations** | “When a game starts, lower the music”: sounds, volumes, Windows events, “if / otherwise” conditions. |
| 🗣️ **Voice effects** | Robot, echo, radio, deep or high voice, in your mic. |
| 🕒 **In the background** | With the window closed, BetterPad stays next to the clock and everything keeps going. |

<table><tr><td width="50%"><img alt="Saving the last 30 seconds" src="assets/gallery/en/BP-Replay-EN.gif"></td><td width="50%"><img alt="Muting your mic in Discord during a sound" src="assets/gallery/en/BP-Mute-EN.gif"></td></tr></table>

<sub>Demo animations: the real interface may differ slightly.</sub>

## How it works

<p align="center"><img src="assets/screenshots/en/how.png" alt="Your voice, sounds and apps arrive in your real mic" width="100%"></p>

Usually, playing music through your mic takes a virtual audio cable, then a different mic in every app. BetterPad adds a small engine to the mic you choose and mixes everything inside it. Your voice stays on, even when no sound is playing.

## Download

Everything is in the **[latest release](https://github.com/sophiebou63-byte/BetterPad/releases/latest)**:

| File | For |
| --- | --- |
| **[BetterPad-0.94.0-Setup.exe](https://github.com/sophiebou63-byte/BetterPad/releases/download/v0.94.0/BetterPad-0.94.0-Setup.exe)** | **Recommended.** Installs for your account and uninstalls from Windows settings. |
| **[BetterPad-0.94.0-portable.zip](https://github.com/sophiebou63-byte/BetterPad/releases/download/v0.94.0/BetterPad-0.94.0-portable.zip)** | No installation: unzip anywhere and run `BetterPad.exe`. |

> **Why does Windows show a warning?** BetterPad doesn't have a signing certificate yet, as they cost money, so Windows doesn't know its publisher. Only download it from this page and, if you like, compare the file's SHA-256 hash with the one in the release. If you have any doubt, don't open it and [ask me](https://github.com/sophiebou63-byte/BetterPad/discussions).

**Update:** close BetterPad, then run the new installer. Your sounds and settings are kept.

**Uninstall and restore your mic:**

1. In BetterPad: Settings › Mic and output › **Remove the engine from the mic**. Do this first.
2. In Windows: Installed apps › BetterPad › Uninstall. You are asked whether to delete your sounds and settings too.
3. PC folders linked to BetterPad are never deleted. With the portable version, just delete its folder after step 1.

## FAQ

<details>
<summary><b>Nobody hears me, or my sounds don’t reach Discord</b></summary>
<br>

1. In Discord › Settings › Voice & Video, choose **the same mic** as in BetterPad › Settings › Mic and output.
2. Check that the engine is installed on that mic.
3. If your voice gets through but sounds are choppy or missing, try turning off Discord's noise suppression: it can mistake a sound effect for noise.
4. Still nothing? Settings › Mic and output › **Reactivate audio**.

</details>

<details>
<summary><b>Do I need admin rights?</b></summary>
<br>

Not to install the app. Yes to install or remove the mic engine: Windows then asks for your approval.

</details>

<details>
<summary><b>Does it work with my mic?</b></summary>
<br>

It has been tested on headset mics and a professional mic, but not on a large scale. Some audio setups may not be compatible. The engine can be removed at any time.

</details>

<details>
<summary><b>My phone won’t connect to the pad</b></summary>
<br>

The phone and the PC must be on the same network, with BetterPad open.

**Common cause: your network is set to "Public" in Windows**, which then blocks other devices. Two ways to fix it:

1. In BetterPad: Settings › Remote › **Repair the firewall**, then accept the Windows prompt. This works on a public network too.
2. Or, if it really is your home network, set it to private in Windows: Settings › Network & internet › your Wi-Fi or Ethernet › **Private network**.

Still nothing? If your PC has several network adapters, pick your router's in "Network". Avoid "guest" Wi-Fi: it often keeps devices from seeing each other, like the Wi-Fi in a hotel or café.

</details>

<details>
<summary><b>Are my sounds or voice sent anywhere?</b></summary>
<br>

No. Everything stays on your PC and local network. Details on the [privacy page](PRIVACY.md).

</details>

<details>
<summary><b>Is it open source?</b></summary>
<br>

No. BetterPad is free for everyone, but its code isn't public.

</details>

## Follow the project

- 🆕 [The app's whole history, since 0.1](CHANGELOG.md)
- 🐞 [Report a bug or suggest an idea](https://github.com/sophiebou63-byte/BetterPad/issues/new/choose)
- 💬 [Ask a question](https://github.com/sophiebou63-byte/BetterPad/discussions)
- 🔒 [Privacy](PRIVACY.md)

## License

BetterPad is **free for everyone**, including streams or videos that earn money. The code and the app remain their author's: you may not copy or resell them. © 2026 SB (soso), all rights reserved. See [LICENSE.txt](LICENSE.txt).
Discord, VRChat, Spotify and Windows belong to their owners. BetterPad is not affiliated with any of them.
