# BetterPad extensions (test version)

> 🧪 **A brand-new system, in testing.** Extensions come with BetterPad **0.50.0**, a test version. Nothing is guaranteed: this system may change, or may not continue. If you'd rather take no risk, [0.46.0](https://github.com/sophiebou63-byte/BetterPad/releases/tag/v0.46.0), without extensions, is still available.

An extension adds a feature to BetterPad. It's a `.betterpad` file: **drop it into the BetterPad window**, or go to **Settings › Extensions › Add an extension**. BetterPad shows its name, author and size, and always asks you to confirm.

- **Official** extensions are signed by SB. Others are flagged: an extension is a program, with the same rights as BetterPad on your PC. Only install what you trust.
- In **Settings › Extensions**, you can turn each extension on or off, remove it, set its options and give its buttons a **keyboard shortcut**. These shortcuts work everywhere, even in game.
- An extension that crashes doesn't take BetterPad down: its problem shows on its card.

## Official extensions

### 🌐 Download · [download](https://github.com/sophiebou63-byte/BetterPad/releases/download/v0.50.0/BetterPad-extension-telechargement-1.0.1.betterpad) (130 MB)
Imports the audio of a video (YouTube, X, TikTok, Twitch, SoundCloud…) **as an MP3, straight into a BetterPad folder**.
- **In BetterPad:** the “Download a sound” card on the home page. Paste the link, pick the folder, and the sound arrives, ready to edit.
- **In your browser:** click “Add to the browser” once and follow the 4 steps shown (Chrome, Brave or Edge). Then: **right-click a video › Import into BetterPad ›** Downloads or one of your folders. “Open in the editor” option.
- If the chosen folder is linked to your PC, the MP3 goes into that folder. Otherwise it goes into `Downloads\BetterPad`. The sound always shows up in the right folder of the app.
- Only links from known sites are accepted, and the included tools are checked before each download. Third-party tools included: yt-dlp, Deno and FFmpeg (LGPL), with their licences.
- ⚠️ Only import what you have the right to use, and respect each site's terms.

### 💬 Twitch chat · [download](https://github.com/sophiebou63-byte/BetterPad/releases/download/v0.50.0/BetterPad-extension-chat-twitch-1.0.0.betterpad)
Your Twitch chat plays your sounds. **No account or password**: the extension only reads the chat.
- Settings: your channel name, then the **allowed sounds folder** (the chat can only play those).
- In the chat: `!son sound name` (the command can be changed). Case and accents don't matter.
- Who can use it: everyone, subs/VIPs/mods, or mods only. Pause between two sounds, and pause per person.
- A sound for **subscriptions**, **raids** and **bits** (from the number of bits you choose).
- A button, with its shortcut, to mute or unmute the chat live.

### 🎮 Game events · [download](https://github.com/sophiebou63-byte/BetterPad/releases/download/v0.50.0/BetterPad-extension-evenements-jeu-1.0.0.betterpad)
Plays a sound when **a word shows up in a game's log**: victory, defeat, kill…
- Pick the game's log file (a text file, often a `.log` in the game or documents folder).
- Up to **6 “word → sound” pairs**, for example “Victory” → applause. Case doesn't matter.
- Only new lines count. Minimum pause between two sounds, shortcut to replay the last event, button to mute.
- Works with games that write what happens to a text file.

### 🎲 Random sound · [download](https://github.com/sophiebou63-byte/BetterPad/releases/download/v0.50.0/BetterPad-extension-son-au-hasard-1.0.1.betterpad)
A small example: a button that plays a random sound from your library. Give it a shortcut to use it in game.

## Build your own extensions

Extensions are made in C# with a **public kit** (`BetterPad.Extensions.dll`), with no access to BetterPad's code. An extension can play, stop and adjust sounds, know what's playing, organise sounds and folders (never deleting a file), have its own settings and shortcuts, and act in the background (chat, game, timer). The kit and its documentation will be shared once the system is stable.
