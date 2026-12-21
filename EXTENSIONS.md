# BetterPad extensions

[🇫🇷 Version française](EXTENSIONS.fr.md) · [Back to BetterPad](README.md) · 📦 **[The download page for extensions and the kit](https://github.com/sophiebou63-byte/BetterPad/releases/tag/extensions)**

<p align="center"><img src="assets/banner-extensions-en.png" alt="Extensions: add only what you need" width="100%"></p>

An extension adds a feature to BetterPad. It's a `.betterpad` file: **drop it into the BetterPad window**, or go to **Settings › Extensions › Add an extension**. BetterPad shows its name, author and size, and always asks you to confirm. They work with BetterPad **0.78.0 or later** (Download 1.0.4: **0.81.0**).

> ⚠️ **Not everything has been fully tested.** All these extensions pass the kit's lab (a fake BetterPad that presses every button). Those that talk to other software (OBS, Streamer.bot, Twitch, music players) haven't all been tried with the real software yet, and their pad buttons were mostly skimmed. [Tell me what you find](https://github.com/sophiebou63-byte/BetterPad/issues/new/choose).

- The extensions on this page are **signed by SB**. An extension from someone else is flagged, and runs **on its own**: if it crashes, BetterPad keeps going. Only install what you trust.
- In **Settings › Extensions**: turn on or off, remove, set up, and give each button a **keyboard shortcut** (even in game).
- Their buttons can go **on the pad**, in the **gaming bar** (right-click the bar) and in your **automations**.

<table>
<tr><td width="50%"><img alt="Turning extensions on" src="assets/gallery/en/BP-AddOns-EN.gif"></td><td width="50%"><img alt="Making an extension" src="assets/gallery/en/BP-Create-EN.gif"></td></tr>
</table>

## 🌐 Official extensions

Three official extensions: **Download**, **Music player** and **Studio effects**.

### Download 1.0.5 · [download](https://github.com/sophiebou63-byte/BetterPad/releases/download/v0.89.0/BetterPad-extension-telechargement-1.0.5.betterpad) (130 MB)
Imports a video's audio (YouTube, X, TikTok, Twitch, SoundCloud…) **as an MP3, straight into a BetterPad folder**.
- **In BetterPad:** the “Download a sound” card on the home page. Paste the link, pick the folder, and the sound arrives, ready to edit.
- **In your browser:** click “Add to the browser” once and follow the steps shown (Chrome, Brave or Edge). Then: **right-click a video › Import into BetterPad**.
- Each download shows up at the bottom right of BetterPad with its progress, and can be stopped.
- Another program can also send it a link, through BetterPad's local API.
- If the chosen folder is linked to your PC, the MP3 goes there. Otherwise it goes to `Downloads\BetterPad`.
- Third-party tools included: yt-dlp, Deno and FFmpeg (LGPL), with their licenses.
- ⚠️ Only import what you have the right to use, and follow each site's terms.

| Extension | What it does |
| --- | --- |
| 🎵 **[Music player 1.0.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-lecteur-musique-1.0.0.betterpad)** | Play/pause, next, previous for Spotify, Deezer, YouTube Music, the Windows player… with no account. The current song shows on the button (Spotify). “New song” for your automations. |
| ✨ **[Studio effects 1.0.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-effets-studio-1.0.0.betterpad)** | Eight editor effects: Radio, Phone, Robot, Megaphone, Echo, Distortion, Reverse, Louder. Select a part, then “Effects…”. |

## 🧪 Capability showcases

Everything else: extensions that work, but that I present as showcases of what an extension can do. Some are handy every day, and they're a good start if you want to make your own.

| Extension | What it shows |
| --- | --- |
| 💬 **[Twitch chat 1.1.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-chat-twitch-1.1.0.betterpad)** | Your chat plays your sounds with `!son name`, only from the folder you allow, with cooldowns. Sounds for subs, raids and bits. No account or password: it only reads the chat. |
| 🎬 **[OBS Studio 1.1.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-obs-studio-1.1.0.betterpad)** | Switch scenes, start or stop streaming and recording, mute the mic, save the replay, from BetterPad, the pad and the gaming bar. Buttons show OBS's state, and your automations can react to OBS. In OBS: Tools › WebSocket Server Settings. *Tried against a fake OBS.* |
| 🤖 **[Streamer.bot 1.0.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-streamer-bot-1.0.0.betterpad)** | Run your Streamer.bot actions (one button per action) and use its Twitch and YouTube events (follow, sub, raid, bits, channel points, super chat…) in your automations. In Streamer.bot: Servers/Clients › WebSocket Server › Start. |
| ⏱️ **[Timer 1.4.2](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-minuteur-1.4.2.betterpad)** | A to-the-second timer that plays the chosen sound at the end. A big countdown page, on the phone too, and several buttons set to different lengths. |
| 📊 **[Dashboard 1.4.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-tableau-de-bord-1.4.0.betterpad)** | Today's most played sounds, pinned sounds and quick controls. “Replay the last sound” and “Talk over”: hold the button and the sounds drop. |
| 🎚️ **[Mix profiles 1.0.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-profils-mixage-1.0.0.betterpad)** | Save your mix (each app's volume, your voice, what's muted or sent) under a name, and recall it with one button: “Game”, “Chat”, “Music”… |
| 🎮 **[Game events 1.0.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-evenements-jeu-1.0.0.betterpad)** | Plays a sound when a word shows up in a game's log (victory, defeat, kill…). Up to 6 events. Works with games that write to a text file. |
| 🎲 **[RPG Tavern 1.0.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-taverne-rpg-1.0.0.betterpad)** | Its own look: golden hexagon buttons, a parchment page, dice (d4 to d20) with the result on the button, ambience sounds. On the PC, the pad and the gaming bar. |
| 🎛️ **[Touch mixing desk 1.0.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-table-mixage-1.0.0.betterpad)** | An interface drawn entirely by the extension (HTML) on the tablet or phone. BetterPad now has its own mixing desk in the pad: this one is an example. |
| 🔀 **[Random sound 1.1.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-son-au-hasard-1.1.0.betterpad)** | The smallest possible extension: a button that plays a random sound, or a random favorite (BetterPad 0.89.0). |

<table>
<tr><td width="50%"><img alt="Twitch chat" src="assets/gallery/en/BP-Twitch-EN.gif"></td><td width="50%"><img alt="Talk over (Dashboard)" src="assets/gallery/en/BP-Talk-EN.gif"></td></tr>
</table>

<table>
<tr><td width="50%"><img alt="RPG Tavern" src="assets/gallery/en/BP-Tavern-EN.gif"></td><td width="50%"><img alt="Studio effects" src="assets/gallery/en/BP-Extensions-EN.gif"></td></tr>
</table>

<sub>Demo animations: the real interface may differ slightly.</sub>

## Build your own extensions

👉 **[Download the creator kit 4.13.3](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-kit-extensions-4.13.3.zip)** (231 KB)

Extensions are made in **C# (.NET 10, Windows)**, with no access to BetterPad's code. The kit contains:
- `outil\BetterPad.Extensions.dll`: what your extension uses to talk to BetterPad.
- `outil\BetterPadKit.exe`: **new** creates a project, **lab** tries it in a fake BetterPad (no mic, nothing touched on your PC), **pack** makes the `.betterpad` file to share.
- `documentation\extensions.md`: the whole documentation, with examples (in French).
- `exemples\`: the code of the extensions on this page (except Download), to build and change.

```
BetterPadKit new MyExtension my-extension
cd MyExtension && dotnet build -c Release -o sortie
copy extension.json sortie\
BetterPadKit lab sortie
BetterPadKit pack sortie MyExtension.betterpad
```

What an extension can do: buttons and pages in BetterPad, on the pad and in the gaming bar (with their state, picture, colors, per-button settings, gestures); play, stop and organize sounds; set the mixer; send live sound; trigger your automations; offer services to other extensions; have its own settings and shortcuts. Other people's extensions run on their own: an error doesn't take BetterPad down.

An extension you make isn't signed by SB: BetterPad flags it and asks for confirmation when installing.
