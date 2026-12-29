# Changes

[🇫🇷 Version française](CHANGELOG.fr.md)

The app's whole history, from the latest to the very first version. Many of these were never released here: their notes are kept to show how it grew. Up to 0.30 it was called MicroLive.

| Month | Version | Milestone |
| --- | --- | --- |
| November 2026 | 0.1 | First prototype |
| November 2026 | 0.3.2 | Its own audio engine |
| November 2026 | 0.4 → 0.9 | Soundboard, recording, editor, instant replay |
| December 2026 | 0.24.5 | Phone pad and studio already there |
| December 2026 | 0.31.0 | MicroLive becomes BetterPad |
| December 2026 | 0.43.0 | Gaming mode, mixer and multitrack editor |
| December 2026 | 0.50.0 | Extensions |
| December 2026 | 0.81.0 | Voice tab, sequences, automations, voice effects, extension kit |
| December 2026 | 0.89.0 | Pad on several devices, gestures, reliability |
| December 2026 | 0.93.0 | Lighter pad, full deletion, protected files |
| December 2026 | 0.94.0 | Ad-blocking browser, import in game, shortcuts to replace |
| December 2026 | 0.96.0 | Browser sound in the mic, extension updates |
| December 2026 | 0.97.1 | Gaming mode stays in front, deletion fixed |
| December 2026 | Beta 6 | Everything can be customized |
| December 2026 | 0.97.2 | Unplugged folders, reliable undo |
| December 2026 | Beta 11 | Free layout, blocks to hide, complete styles |
| December 2026 | 0.98.1 | The beta becomes the official version |

**Jump to:** [the pad, 0.17 to 0.27](#pad) · [the early days, 0.1 to 0.14](#debuts)

## 0.98.1 · The beta becomes the official version

> Only one BetterPad from now on. It has everything the betas brought, and the installer replaces both the stable version and the beta while keeping your sounds, settings and look. 0.98.0 was never released on its own.

**Sound**
- **Missing headset:** “Mic and me” no longer plays into the mic if the chosen output is missing.
- **Stop all:** a sound still getting ready no longer starts afterwards. Stopping one sound also stops it in your headset.
- **Volume asked for by an extension or the local API:** it now applies in the mic too.

**Linked folders**
- **A moved sound that was found again** plays the right file, even if another one took its old name.
- **A folder linked elsewhere while files are waiting:** BetterPad asks before sending them there.
- **A sound removed while its drive was unplugged** no longer comes back.

**Extensions and automations**
- A disabled extension stays disabled, and stopping one while it starts really stops it.
- Each idle time starts at its own time: 2 and 15 minutes no longer go off together.
- A voice effect at 0% is applied. In your older automations, a 0 becomes an empty box, which keeps the current amount: type 0 again if you really wanted 0%.

## Beta 11 · Put everything where you want

> A beta, next to the stable 0.97.2. Betas 7 to 10 were never released on their own.

- **Put everything where you want**: menu, folders, mixer, player, tabs, logo, top buttons. Move and resize each block with the mouse.
- **Hide what you don't use**: a menu, a button, a block, a settings page. Three ready-made views: Everything, Simple, Just the sounds.
- **Complete styles**: one click saves the colors, pictures, icons, layout and gaming bar. “Update” adds your latest changes.
- **Tidier gaming bar**: clean corners, and a second picture when a button is on.
- **Lighter**: it opens faster and uses about 30% less memory in my measurements.
- **Unplugged drive?** A sound filed into a missing linked folder waits, and its file follows when the folder comes back.
- **Undo you can trust**, in the app and in the studio, with a warning if the disk refuses to save.

## 0.97.2 · Unplugged folders, reliable undo

**Linked folders**
- **Folder missing from the PC (unplugged drive):** a sound filed into it waits. Its file stays where it is and follows when the folder comes back, even after closing BetterPad.
- **A file replaced by another one of the same size and date** is now noticed. “Refresh” really rereads every file, so it can take a little longer on big folders.
- **A file that can't be read:** a message says so, and nothing moves.

**Undo**
- A sound removed, added again, then Undo: your settings come back on the sound already there, with no duplicate. Its picture, pad buttons and automations follow.
- An import refused by the disk no longer leaves a trace in Undo.

**Browser 2.5.1**

- Pick up where you left off: your tabs come back when you open it. History, address suggestions, find in page, zoom per site and fullscreen. A private window always stays in BetterPad, and clearing data only affects the mode you do it from.
- **Download 1.1.1**: each window shows its own download.

## Beta 6 · Everything can be customized

> A beta, next to the stable 0.97.1.

- **The studio**: colors, shapes, font, logo, icons, background pictures, layout and gaming bar, with nine ready-made styles and style sharing.
- **The same files as your usual BetterPad**: sounds, folders, hotkeys, settings and extensions. A backup is made first, and you can change your mind.
- **Drag and drop your pictures** onto a button, a tab, the logo or the background, in the app and in the gaming bar.
- **Your extensions can be customized**: icon, name, order, and where their menu sits. They can take the app's colors.
- **Restore one part only**: colors, pictures, gaming bar… The rest doesn't move.
- **Easier to read**: names no longer cut off in a narrow menu, clear texts over a picture.

**Browser 2.4.1**

- Tabs respond to every click again: switching, closing, right-click menu.
- A video keeps playing when you open or look at another tab.
- Right-click a link: “Open in a new tab”.

## 0.97.1 · Deletion fixed

- **A sound whose original file changed on the PC can be fully deleted again.** BetterPad tells you the file changed, then moves its current version to the recycle bin.
- A removed sound no longer comes back on its own from a linked folder.

## 0.97.0 · Gaming mode stays in front

> Never released on its own: everything is in 0.97.1.

- **It comes back to the front right away** when the game or another program covers it: under half a second, instead of two seconds.
- So does the playback bar, even while a list or a menu is open.
- An exclusive fullscreen game still hides it: switch the game to “borderless”.

## 0.96.0 · The browser's sound in your mic

> Tried with real sound, not yet with a friend on the other end.

**An extension's sound in the mic**
- **Browser 2.4.0: a “Micro” button** sends its sound into your mic in one click, without streaming your apps. Also for the gaming bar, the pad and a shortcut.
- Its own mixer strip: volume, mute, send. Off at every start; “Stop everything”, disabling or closing the extension cuts it.
- API 4.15 for extension creators.

## 0.95.0 · Extension updates and sleeping tabs

> Never released on its own: everything is in 0.96.0.

- Already downloaded extension updates are spotted, and the previous version can be put back.
- The space each extension takes is shown. An official extension never accepts an unsigned update.
- Linked folders: a new file is announced right away, with a progress box.
- Browser: a hidden, silent tab goes to sleep after 15 minutes.

## 0.94.0 · Ad-blocking browser, import in game and shortcuts to replace

> The Browser and the import were tested with real videos, but not in a real game.

**Shortcuts**
- **Shortcut already used: BetterPad says by what, and offers to replace it.** “Ctrl+F7 is already used by: the sound “Airhorn””: “Replace” takes it from the old one and gives it to the new one.
- Works for sounds, clips, recording, “Stop everything”, gaming mode, streaming, the last moments, extensions, and from the pad.
- Shortcut held by another program on the PC: BetterPad tells you, and you can keep it anyway.
- Extension shortcuts weren't checked: two actions could share the same key. Fixed.
- A refused “Stop everything” or “gaming mode” shortcut stayed in place and then stopped every other setting from being saved. Fixed.

**Linked folders**
- A folder linked to a missing network share could freeze BetterPad for several seconds. It's now checked on the side, without holding up the window.

**Extensions**
- An extension can follow BetterPad's colors, desktop and gaming mode, and change live.
- An official extension can ask to run in a separate program. The Browser does.
- **New official extension: Browser 2.2.0.** **Download 1.1.0** works in gaming mode and hand in hand with the Browser.

## 0.93.0 · Lighter pad, full deletion and protected files

> Brings together the work done since 0.89.0. The pad was tested in a browser, not on a real phone.

**Pad (phone and tablet)**
- **Much lighter.** As soon as a sound played, the page redrew every button 60 times a second. In a browser slowed down to act like a phone, it used 97% of the processor; now it's under 4%. It looks the same.
- Playing a sound no longer rebuilds the page, changing one picture no longer downloads all the others again, and a sleeping phone no longer slows the others down.
- **Extension button held with several fingers**, or on two devices: the effect lasts until the last finger is lifted.

**Files and deletion**
- **“Delete everything”** is offered everywhere: PC window, editor, gaming bar and pad. BetterPad's copy, its older versions and your original file go to the Windows Recycle Bin together. If your original file has to go, BetterPad asks first and shows where it is.
- **Right-click a folder**: “Delete the folder and its sounds…”.
- **Files no sound uses any more** (Settings › Sound files): see the copies left behind and move them to the Recycle Bin. Nothing goes without your agreement.
- **PC switched off in the middle** of a deletion or a recording: BetterPad recovers the file at the next start.
- **Long sounds**: the disk space they take is shown, with a limit you choose (2 to 50 GB) and a “Clear now” button. Deleting a long sound also frees its prepared copy.
- **File locked by another program** while it's being moved: BetterPad tries again on its own. If a save is refused (disk full), everything goes back to how it was.
- Deleting several sounds: the report separates what was removed, moved to the bin, kept or failed.

**Gaming mode**
- **Source of the last moments**, straight from the bar: PC and mic, PC only, or the apps you choose.
- **Order of the bar's buttons**: right-click the bar, then use the arrows.
- **Voice protection** button in the bar.
- Each time gaming mode opened, a whole window stayed in memory. Fixed.

**App**
- **Crash fixed** when playing or resuming a clip with a listening point.
- The clip player and the built-in player now share the same pause and position.
- **Home**: drag a button onto another to change the order.
- **Editor**: the bin button opens its menu again on the desktop, and every button stays visible in a small window.

## 0.89.0 · Pad on several devices, gestures and reliability

> Brings together the work done since 0.81.0. The pad was tested in a simulated browser, not on a real phone.

**Pad (phone and tablet)**
- **Several devices on the same pad**: changes to different buttons are combined. If two devices change the same button, or move it to two places, the pad tells you.
- **Offline**: a change is kept on the phone right away and sent when it reconnects. If the phone can't keep it, the pad says so.
- **Gestures in mini-folders**: extension buttons understand double tap, long press, swipe, repeat and hold there too.
- **“Ask to confirm”** now covers every gesture and the “Trigger” menu: nothing is sent before you agree, and the agreement only counts for the command you saw.
- **“Stop everything”** also stops sequences (even during a pause) and taps still waiting. Pressing a running sequence again stops it.
- **Sequences**: extension actions are back in the list, each step waits for its sound to start, and a step whose target is gone is reported.
- **Held buttons**: two fingers make two presses, and a held action is always released, even if the folder closes or you leave the page.
- Moving a volume no longer makes the PC resend your whole library.

**App**
- **Left menu**: right-click it to choose what it shows. “Editor” left it, since it's already at the top. Folders always stay visible.
- **Editor**: a new save choice, **“Replace the sound without keeping a backup”** (the old version goes to the Windows Recycle Bin). An effect on the mix never lands on a muted track. The undo history is limited to 768 MB and the Undo button shows what it uses.
- **Import**: a file Windows can't read is refused instead of being added silently. Importing settings is all-or-nothing, and now includes your voice effect and voice presets.
- **Last moments**: the memory used is shown for the length you choose (about 110 MB for 10 minutes).

**Extensions**
- **Isolated extensions**: importing a sound and opening the editor work, presses and releases arrive in order, finished audio sources and tasks are freed, and a failed start leaves nothing running.
- **Updates keep your choices**: a turned-off extension stays off, “Isolated” is kept, and the previous version comes back if the new one doesn't start, even later.
- **New for creators** (API 4.13): favorites, theme proposals, buttons in the top bar, the mixer, the Voice tab and on sound cards, and `"apiMinor"` in `extension.json`.
- **Timer 1.4.2**: the length shown is the one started, on the PC and the pad, and 0 min 0 s no longer rings. **Random sound 1.1.0**: a random favorite.
- **Creator kit 4.13.3**: `new` offers a template per use (button, page, web page, effect, service), `check` follows the same rules as BetterPad, and `pack` never damages the previous package.

**Fixes**
- In “original files” mode, a new sound made in the editor keeps its file. Before, the entry could end up with no sound.
- Two sounds sharing the same file no longer change together when you edit one of them.

## 0.81.0 · Voice tab, sequences, Windows mixer, voice effects, automations and extension kit

> Brings together the work done since 0.50.0 (replaces 0.78.0). **Not everything has been fully tested.** The new pad features (mixing desk and its settings panel, faders, sequences, effect buttons, confirmations, gestures, extension pages) were mostly skimmed during testing, in a browser rather than on a real phone. The voice effects haven't been tried with a real microphone yet. If something goes wrong, [tell me](https://github.com/sophiebou63-byte/BetterPad/issues/new/choose).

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

## 0.50.0 · Test version: extensions

> 🧪 Test version. A brand-new system, with no guarantee it will continue.

- **Extensions**: drop a `.betterpad` file into BetterPad to add a feature. Turn each extension on or off, remove it and set it up in Settings › Extensions. Official extensions are signed. See [extensions](EXTENSIONS.md).
- **Keyboard shortcuts for extension buttons**, working everywhere, even in game.
- **Official extensions**: Download (a video's audio as an MP3, with right-click in the browser), Twitch chat, Game events, Random sound.
- **Local API** (Settings › Remote › Local API): a tool on this PC, such as a Stream Deck, can play your sounds. It only works from this PC, with a token.

## 0.46.0 · Clips always at hand

- **The clip manager is always visible in both editors**, even with no clip yet or in a small window. A clip keeps a part of a sound without changing it or creating a file.
- **Foldable sections in the gaming editor**: click a title to save space. BetterPad remembers your choice.
- Fix: the “Add a sound” list closes when you click elsewhere.

## 0.45.0 · The gaming editor and mixer shrink to an icon *(never released here)*

- **Shrink the gaming editor or mixer to a small icon**, and reopen it with one click.
- **Clip manager in the editor**, as on the pad: play, set from the selection, hotkey, loop, rename, or turn into a sound.
- The gaming editor has the same rounded frame as the bar. Volume sliders are longer on the pad on large screens.

## 0.44.0 · The mixer and your clips in gaming mode *(never released here)*

- **The app mixer opens in its own window in gaming mode**, without hiding the bar.
- **Your clips are in the gaming folder list**, with their hotkeys.
- **A line moves along the waveform** while a part is streaming.
- Fix: the gaming folder list, settings and menus no longer close by themselves.
- Fix: the interface size changes when you release the slider, not while you drag it.
- The gaming search takes the keyboard more reliably.

## 0.43.1 · Settings protected and menus fixed

- **Fix: menus opened from the “⋯” button showed squares instead of text.**
- Opening an older version no longer erases your interface, colors or gaming mode settings.
- If Windows still starts an older version, BetterPad replaces it with this one.
- A message tells you when an older version is already open.

## 0.43.0 · Clean up and drag sounds without leaving the game

- **Right-click a sound in gaming mode**: preview it, edit it, give it a hotkey, rename it, move it, or delete it.
- **Drag a sound** from the gaming panel onto a track of its editor.
- **Delete a capture you don’t want** straight from the gaming editor. Also on the phone pad, from the Studio or a button’s menu.
- BetterPad always asks first. Deleted files go to the Windows Recycle Bin.

## 0.42.1 · A pencil on the mini bar *(never released here)*

- The gaming mini bar has a pencil that opens your last capture in the editor. A dot lights up on it when one is ready.

## 0.42.0 · Nicer home, easier to find gaming mode

- **Redesigned home tools**, matching the interface. Each card shows its state: off, live, or how long it has been recording.
- **Gaming mode** has its own card on the home page and a clear button at the top.
- Instant replay shows its memory filling up.
- In small windows, every tab stays visible.
- Guide, first-visit tips and help magnifier updated for everything added since 0.38.

## 0.41.0 · Stream a part without saving it *(never released here)*

- **Stream the selection** from the editor: the chosen part goes into your mic as you hear it, with no file saved. Also on the phone pad.
- In gaming mode, "Edit last" opens the moment you just captured.
- **Choose the size** of the gaming bar, panel and editor by dragging their corner.
- Mini bar with icons: record, stream, play/pause and stop.
- Create a clip straight from the editor.
- The mixer on the right can be folded (Neon interface).
- Pad: trim a block with your finger, without the view moving.

## 0.40.0 · A real studio on your phone *(never released here)*

- Pad Studio: **add sounds while editing** and layer up to 8 tracks.
- Redo, keep the selection, and trim blocks.
- On a phone, the useful actions stay under your thumb. On a PC, keyboard shortcuts.
- When saving, the pad asks what to do with silence between blocks.
- Fix: in English, the pad's save button was called "Record".

## 0.39.0 · Gaming mode and colors *(never released here)*

- **Gaming mode**: a bar in front of windowed or borderless games, with instant replay, recording, streaming, stop and editor.
- Full panel: search, folders, favorites, compact mode, opacity and mix.
- Clicking the bar doesn't take you out of the game. BetterPad injects nothing into games.
- **Color chart**: one color for the app, another for gaming mode. Thirteen ready-made, or your own.
- Fix: the mouse wheel could lower a voice set above 150 %.

## 0.38.0 · Folders under your control, and mic switching *(never released here)*

- **Linked folders**: nothing is added without your say. "Refresh" offers the new files: add them all or choose one by one.
- **Switch mics** in one click, even while streaming.
- First launch: BetterPad offers to set up your mic.
- Headphone volume: lower what you hear without changing what your friends hear.
- Clearer folder menu, and free space after the end of a sound in the editor.
- Fixes: an unplugged drive no longer makes sounds look deleted; a file replaced on the PC is now updated in BetterPad.

## 0.37.0 · Editor next to the app, and lists your way

- The **editor** opens next to the app and snaps to its edge like a puzzle piece. You can keep using BetterPad while editing.
- Drag a BetterPad sound or an audio file from your PC straight onto a track.
- Trimming leaves the block in place, so you can adjust it as often as you like. Before saving, BetterPad asks what to do with silence between blocks.
- Playback buttons turn into Pause; new "From the start" and "Stop" buttons.
- **Choose the folders to show** from the Folder column, and give each folder a color.
- Home page columns can be chosen, moved and resized, with clearer headers everywhere.
- Streaming can start with no app enabled; the mixer scrolls with the mouse wheel.
- Fixes: in English, a row could show another sound's star or shortcut; on wide phones, the pad's top bar was cut off.

## 0.36.0 · Neon interface, mixer and tabbed home

- New **Neon interface** (Settings › Appearance and language): tabs in the top bar, foldable sidebar, mixer next to your sounds. It is the default for new users; nobody else is switched.
- The Streaming tab becomes a **mixer**: one strip for your voice, your sounds and each app, with volume, level and mute. Mute cuts a source in the mic only; you still hear it.
- Measured delay and level history while streaming.
- **Tabbed home**: Favorites, Recent, Added, Most used, Clips.
- Colored folder icons with the number of sounds.
- The illustrated Sakura interface is marked as a project: it is not finished.

## 0.35.0 · Multitrack editor *(never released here)*

- **Up to 8 tracks** to layer sounds and music, each with its volume and mute.
- **Trim by dragging a block's edge**; drag back to recover the sound.
- Select several blocks with Ctrl+click to move, remove, copy or fade them together.
- "Keep selection" button, undo and redo at the top, and a warning when the mix is too loud.

## 0.34.0 · Home tools and first-visit help *(never released here)*

- Home tools: stream, record, save the last 10 s to 1 min, open the editor. You choose and order them.
- Editor available from every page, even empty, with a search to add sounds from your library.
- A square next to a playing sound stops only that one.
- Choice of columns on the Clips page.
- Option to also change your original files when you rename or replace a sound (off by default).
- Extra confirmation before deleting files, and short tips the first time you open a page.

## 0.33.0 · Clips page, undo and redo *(never released here)*

- **Undo and redo** across the app (Ctrl+Z, Ctrl+Y) until it closes.
- New **Clips** page, and clips as soundboard buttons without creating a file.
- Sound editor with a clearer layout.
- On first start, choose between keeping copies or using your own files.
- "Updates" button that opens the GitHub page. BetterPad never connects to it by itself.
- Fix: some choices in Settings were black on a dark background.

## 0.32.0 · Help magnifier

- **Help magnifier**: click any outlined element to see what it does. The card can be detached.
- "Recently added" on the home page, and new guide pages.
- Fixes: crash when right-clicking the table header; dragging several selected sounds now moves them all.

## 0.31.0 · MicroLive becomes BetterPad

- New name and logo. Your sounds and settings are kept.
- Table columns you can choose and move.
- Linking a folder or changing the recordings folder offers to copy or move the files.
- Several fonts, smooth scrolling, and the start beep is no longer recorded.

## 0.30.0 · Installer and original files *(never released here)*

- Installer without administrator rights.
- Volume, loop and shortcut directly in the table; drag sounds onto folders.
- Choice between copies and your original files.
- Clear message when the mic is not ready, and a guide with chapters and zoom.

## 0.29.0 · Settings, languages and guide *(never released here)*

- Settings sorted into sections, with export, import and reset.
- Light, dark or Windows mode; French or English.
- Illustrated guide, shortcut to stop all sounds, and start with Windows.

## 0.28.0 · Linked folders *(never released here)*

- **Folders linked to your PC**: files you add there arrive by themselves, without duplicates.
- Copies named like your sounds, and a choice of recordings folder.

<a id="pad"></a>

# MicroLive: the pad grows (0.17 to 0.27)

## 0.27.0 · Pad profiles

- **Several pads** to choose from (profiles): create, copy or rename them. Switching never deletes anything.
- The pad search becomes a magnifier in the tab row.
- Cleaner recordings and instant replays when the sound is loud.

## 0.26.9 · Pad folders easier to set up

- Open, move or delete a pad folder from the top of its sheet, with a clear "Settings" button.

## 0.26.8 · Mini-folders on the pad

- **Group several buttons in a pad folder**: drag them onto it, open it with a tap.
- When deleting a folder, choose whether to keep its buttons.

## 0.26.7 · Free placement on the pad

- Buttons stick to their neighbors, to the quarter cell or to the pixel.
- The pad’s scrollbar is hidden, with a button to show it.

## 0.26.6 · Instant replay counter

- The counter shows the time **not saved yet**: saving 10 seconds takes them off.

## 0.26.5 · Waveform fixed

- Fixed a part of the waveform missing on screen. The sound itself was fine.

## 0.26.4 · Smoother editor

- Resizing the editor no longer slows it down.
- **Preview volume** and a **Pause** button, in the app and on the pad.

## 0.26.3 · Sound name after editing

- Replacing a sound in the editor now also applies the new name you typed.

## 0.26.2 · Back to the classic mic

- The virtual outputs from 0.26.0 and 0.26.1 are removed: too complicated. Everything goes through your real mic again.
- The pad search moves above the pages.

## 0.26.1 · Mic choice and pad search

- A button to change mic or output without getting stuck.
- **Search the whole library from the pad.**

## 0.26.0 · Trial of separate virtual outputs

- Trial: voice only to Discord, sounds to games. Dropped in 0.26.2.

## 0.25.1 · Choose the protection hotkey

- Voice protection accepts the key combination you want.

## 0.25.0 · Voice protection

- **Mutes your mic in an app (Discord…) while certain sounds play**, using that app’s own hotkey.
- Can be set from the pad, with a shield button.

## 0.24.9 · Menu inside the button name

- On the pad, tapping the name of a picture button opens its menu; tapping the picture plays the sound.

## 0.24.8 · Preview from the pad

- **Preview a sound on the phone** without sending it to the mic.
- Choose which clip a button plays.

## 0.24.7 · Change a page’s folder

- Changing the folder of a pad page replaces its sounds properly, or keeps them if you prefer.

## 0.24.6 · Capture sources from the pad

- Choose on the pad what gets recorded: PC, apps, mic. Separate settings for recording and instant replay.

## 0.24.5 · More reliable touch pad

- One tap no longer triggers two actions.
- Remove or delete a sound from the pad’s studio, using the Windows Recycle Bin.
- Clips are only created when you ask for them.

## 0.24.4 · Large libraries

- The grid stays light even with many sounds.

## 0.24.3 · Hotkeys always active

- Hotkeys work during an import or with the editor open.
- Pad studio: your edit comes back after a Wi-Fi drop.

## 0.24.2 · Protected library

- **Automatic daily backup**, and a button to restore it if something goes wrong.
- Sending files to the Recycle Bin no longer freezes the app.

## 0.24.1 · Fast import and duplicates

- Import many files with a progress bar and a Cancel button.
- Files already in the library are recognized, even under another name.

## 0.24.0 · Lighter app and pad

- No more short freeze each time a sound plays.
- Volume changes are heard right away.
- The editor asks before dropping an edit.

## 0.23.3 · Smoother scrolling

- Smoother mouse wheel and folder switching.

## 0.23.2 · Lighter interface

- The illustrated interface asks far less of the graphics card.

## 0.23.1 · Navigation without freezes

- Changing view or folder no longer freezes the app.

## 0.23.0 · Cleaner sound

- **Anti-click fades** when sounds start, pause and stop.
- Gentler limiter: a loud sound no longer distorts your voice.

## 0.22.0 · Stable sound and instant navigation

- No more dropouts coming back over time.
- Automatic recovery after sleep or an unplugged mic.
- Pages open right away.

## 0.21.0 · Play, Pause and Stop on the pad

- Three big buttons at the bottom of the pad.
- An error no longer closes the app while live, and only one window opens at a time.

## 0.20.6 · Two-column pad home

- Favorites on the left, recent sounds on the right.
- Two previews: "from here" or "the selection".

## 0.20.5 · Copy the selection or the block

- Two separate buttons to copy a part or a whole block.
- Button pictures crop themselves, and the pad editor can use the full width.

## 0.20.4 · Separate playback point

- Clicking the waveform sets a playback point without losing the selection.

## 0.20.3 · Copy, paste and zoom

- **Copy and paste** between sounds, and between the app and the pad.
- Zoom in the clip selector.

## 0.20.2 · Free sizes on the pad

- Drag a button’s corner to resize it.
- Custom order, and pictures filling the whole button.

## 0.20.1 · Pad updated live

- Favorites and recent sounds follow the PC right away.
- One sound can have several buttons.

## 0.20.0 · Block editor and drag and drop

- **The editor works with blocks**: cut, move, and drag fades with the mouse.
- **Drag files or folders** into the library.
- Find an original file that was moved.

## 0.19.1 · Bigger pictures on the pad

- Bigger pictures, and right-click no longer opens the browser’s menu.

## 0.19.0 · Pad mini-menu and volumes

- A ▾ menu on each button: loop, pause, volume, favorite.
- Buttons show what is playing and the time left.
- **Volume of your voice** and of your apps, in the app and on the pad.

## 0.18.2 · A sound from a clip

- Save only the part you chose, or turn a clip into a new sound.

## 0.18.1 · Right-click fix

- Right-clicking a sound no longer closes the app.
- Several clips per sound on the pad too.

## 0.18.0 · Several clips and automatic lowering

- **Several clips per sound**, each with its own loop and hotkey.
- **Music lowers when you talk**, or while a sound plays.
- Select several sounds at once.

## 0.17.5 · Right-click and loops

- Right-click a sound for its options; the same hotkey starts and stops a loop.

## 0.17.4 · More compatible mics

- The engine accepts many more mics and formats, and undoes everything if the setup fails.

## 0.17.3 · Sakura artwork cleaned up

- Panels of the illustrated interface redrawn.

## 0.17.2 · Grid with icons

- List or grid in the Original interface, with an icon for each sound.

## 0.17.1 · Manage sounds from the pad

- Rename, move, create a clip or a hotkey from the phone.

## 0.17.0 · The phone pad

- **Your phone becomes a remote**: scan the QR code, build your pages and buttons.
- **Studio on the phone** to record and trim sounds.

<a id="debuts"></a>

# MicroLive: the early days (0.1 to 0.14)

## 0.14.0 · Illustrated interface

- New drawn interface, with cherry trees and lanterns (the future Sakura).
- A personal icon for each sound.

## 0.10.0 · Styles and icons

- First layouts, styles and personal icons.

## 0.9.3 · Two mics

- Mix two mics and choose where the sound goes.

## 0.9.1 · Sturdier instant replay

- The memory keeps going even if a source drops for a moment.

## 0.9.0 · Clips and Recycle Bin

- **Pick a part on the waveform** and play it, looped or with its own hotkey.
- Remove a sound, or delete its files too.
- One folder for all recordings.

## 0.8 · Folder order and fades

- Arrange your folders in the order you like.
- Fade-in, fade-out and softer cuts.

## 0.7 · Cut parts out

- Delete a part of a sound, and undo if needed.
- Customizable home, and sorting by favorites.

## 0.6 · Instant replay

- **Save what just happened**, from 10 seconds to 10 minutes.
- Stream all the PC’s sound at once.

## 0.5 · Recording, editor and hotkeys

- **Record** the PC, an app or the mic.
- First editor, with the sound’s waveform.
- One hotkey per sound, even minimized.

## 0.4 · The soundboard

- **Import your sounds**, sort them into folders and play them into your mic.
- Favorites, search, loop and volume for each sound.

## 0.3.2 · Its own audio engine

- **The app’s own audio engine**, installed in your real mic, with no virtual cable and no reboot.
- Setup checks itself and undoes everything if it fails.

## 0.1 · The very first prototype

- Sends the sound of one or more chosen apps into the mic, along with your voice.

*Notes for versions 0.2, 0.3.0, 0.3.1, 0.9.2, 0.11 to 0.13, 0.15 and 0.16 could not be found.*
