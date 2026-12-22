# Extensions BetterPad

[🇬🇧 English version](EXTENSIONS.md) · [Retour à BetterPad](README.fr.md) · 📦 **[La page de téléchargement des extensions et du kit](https://github.com/sophiebou63-byte/BetterPad/releases/tag/extensions)**

<p align="center"><img src="assets/banner-extensions-fr.png" alt="Extensions : ajoute seulement ce qui te sert" width="100%"></p>

Une extension ajoute une fonction à BetterPad. C'est un fichier `.betterpad` : **glisse-le dans la fenêtre de BetterPad**, ou va dans **Paramètres › Extensions › Ajouter une extension**. BetterPad te montre son nom, son auteur et sa taille, et te demande toujours de confirmer. Elles marchent avec BetterPad **0.78.0 ou plus récent** (Téléchargement : **0.81.0**, Navigateur : **0.94.0**).

> ⚠️ **Tout n'a pas été entièrement testé.** Toutes ces extensions passent le labo du kit (un faux BetterPad qui appuie sur chaque bouton). Celles qui parlent à un autre logiciel (OBS, Streamer.bot, Twitch, lecteurs de musique) n'ont pas encore toutes été essayées avec le vrai logiciel, et leurs boutons sur le pad ont surtout été survolés. [Dis-moi ce que tu vois](https://github.com/sophiebou63-byte/BetterPad/issues/new/choose).

- Les extensions de cette page sont **signées par SB**. Une extension d'une autre personne est signalée, et tourne **à part** : si elle plante, BetterPad continue. Installe seulement ce en quoi tu as confiance.
- Dans **Paramètres › Extensions** : activer, désactiver, retirer, régler, et donner un **raccourci clavier** à chaque bouton (même en jeu).
- Leurs boutons peuvent aller **sur le pad**, dans la **barre gaming** (clic droit sur la barre) et dans tes **automatisations**.

<table>
<tr><td width="50%"><img alt="Activer les extensions" src="assets/gallery/fr/BP-AddOns-FR.gif"></td><td width="50%"><img alt="Créer une extension" src="assets/gallery/fr/BP-Create-FR.gif"></td></tr>
</table>

## 🌐 Les extensions officielles

Les quatre extensions officielles. Un clic sur le nom lance le téléchargement.

| Extension (clique pour télécharger) | Ce qu'elle fait | Taille |
| --- | --- | --- |
| 🌐 **[Navigateur 2.2.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-navigateur-2.2.0.betterpad)** | Le web par-dessus ton jeu, sans les pubs ni les pisteurs. Demande BetterPad 0.94.0. | 9,3 Mo |
| ⬇️ **[Téléchargement 1.1.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-telechargement-1.1.0.betterpad)** | L'audio d'une vidéo (YouTube, X, TikTok…) en MP3, directement dans un dossier de BetterPad. | 130 Mo |
| 🎵 **[Lecteur de musique 1.0.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-lecteur-musique-1.0.0.betterpad)** | Lecture/pause, suivant, précédent pour Spotify, Deezer, YouTube Music… sans compte. | 7 Ko |
| ✨ **[Effets Studio 1.0.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-effets-studio-1.0.0.betterpad)** | Huit effets pour l'éditeur : Radio, Téléphone, Robot, Mégaphone, Écho… | 9 Ko |

<p align="center"><img alt="Le Navigateur, son bouclier et la fenêtre de Téléchargement, aux couleurs du mode gaming" src="assets/screenshots/fr/browser.png" width="100%"></p>

### 🌐 + ⬇️ Navigateur et Téléchargement : le duo

**Tu regardes une vidéo par-dessus ton jeu, sans les pubs. Un son te plaît ? Un clic, et son audio est dans BetterPad, prêt à jouer dans ton micro.** Tu n'as pas quitté la partie.

1. Ouvre le Navigateur depuis la barre gaming, le pad ou un raccourci.
2. Sur une vidéo (YouTube, X, TikTok…), clique sur la flèche à côté du bouclier et choisis le dossier.
3. Le pourcentage s'affiche. À la fin, « Écouter » joue le son pour toi seul.

- 🛡️ **Anti-pub, même dans les vidéos YouTube**, et pisteurs bloqués dès l'installation, grâce à uBlock Origin Lite.
- 🔒 **Prudent par défaut** : connexion protégée d'abord, micro, caméra et position demandés à chaque fois, avertissement avant de télécharger un programme, fenêtre privée.
- 🎮 **Fait pour le jeu** : opacité, mode compact, clics qui traversent vers le jeu, couleurs du mode gaming.
- 🧩 **Chacune marche aussi seule.** Ensemble, elles se parlent toutes seules : rien à régler.

> **À savoir.** Le Navigateur demande BetterPad 0.94.0. YouTube et Twitch changent souvent leurs pubs : certaines peuvent passer, surtout sur Twitch. La fenêtre reste devant un jeu en fenêtre ou sans bordure, pas en plein écran exclusif. Tout a été essayé avec de vraies vidéos, mais pas encore dans un vrai jeu : [dis-moi](https://github.com/sophiebou63-byte/BetterPad/issues/new/choose) ce que tu vois. Importe seulement ce que tu as le droit d'utiliser.

### Navigateur 2.2.0 · [télécharger](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-navigateur-2.2.0.betterpad) (9,3 Mo)
Des fenêtres web qui restent devant ton jeu, aux couleurs de BetterPad. Demande BetterPad **0.94.0**.

**🛡️ Un vrai bouclier, allumé dès l'installation**
- **Anti-pub, même dans les vidéos YouTube**, avec uBlock Origin Lite, livré dans l'extension.
- **Pisteurs bloqués**, et adresses nettoyées de leurs codes de suivi (utm, fbclid…).
- **« Ne vendez pas mes données »** : le signal est envoyé à chaque site (Global Privacy Control).
- Un compteur montre ce qui est bloqué. Un clic pour l'éteindre sur un seul site, ou passer en Strict.

**🔒 La sécurité sans y penser**
- **HTTPS d'abord** : un site sans connexion protégée demande ton accord. Un faux certificat est refusé.
- **Micro, caméra et position** demandés à chaque fois. Notifications et fenêtres surgissantes refusées.
- **Téléchargements** toujours demandés, avec un avertissement pour les programmes.
- **Fenêtre privée** : tout est effacé à la fermeture. Aucun mot de passe n'est enregistré.
- Il tourne dans un programme à part : s'il a un souci, BetterPad continue.

**🎮 Fait pour le jeu**
- Opacité, mode compact, et des clics qui traversent vers le jeu.
- Quatre fenêtres, douze onglets chacune, commandées aussi depuis la barre gaming, le pad et tes raccourcis.

**⬇️ Avec Téléchargement**
- La flèche à côté du bouclier, le clic droit sur un lien, ou le bouton « Importer la page » de la barre gaming.
- Tu choisis le dossier, tu vois le pourcentage, tu peux arrêter. « Écouter » joue le son sans l'envoyer dans le micro.
- Un MP3 ou un WAV téléchargé sur un site peut aussi être ajouté à BetterPad.

<sub>uBlock Origin Lite, © Raymond Hill, [licence GPL 3](https://github.com/uBlockOrigin/uBOL-home). Le moteur est celui de Microsoft Edge, déjà présent dans Windows. SmartScreen de Microsoft vérifie les sites dangereux et peut envoyer leur adresse à Microsoft.</sub>

### Téléchargement 1.1.0 · [télécharger](https://github.com/sophiebou63-byte/BetterPad/releases/download/v0.94.0/BetterPad-extension-telechargement-1.1.0.betterpad) (130 Mo)
Importe l'audio d'une vidéo (YouTube, X, TikTok, Twitch, SoundCloud…) **en MP3, directement dans un dossier de BetterPad**.
- **Dans BetterPad :** carte « Télécharger un son » sur l'accueil. Colle le lien, choisis le dossier, et le son arrive, prêt à être édité.
- **En jeu :** « Télécharger » dans la barre gaming ou sur le pad ouvre sa fenêtre devant le jeu. « Télécharger le lien copié » n'ouvre rien du tout.
- **Avec le Navigateur de BetterPad :** un clic sur la flèche, voir plus haut.
- **Dans ton navigateur :** clique une fois sur « Ajouter au navigateur » et suis les étapes affichées (Chrome, Brave ou Edge). Ensuite : **clic droit sur une vidéo › Importer dans BetterPad**.
- Chaque téléchargement apparaît en bas à droite de BetterPad avec sa progression, et peut être arrêté.
- Un autre programme peut aussi lui demander un lien, avec l'API locale de BetterPad.
- Si le dossier choisi est relié à ton PC, le MP3 va dans ce dossier. Sinon, il va dans `Téléchargements\BetterPad`.
- Outils tiers inclus : yt-dlp, Deno et FFmpeg (LGPL), avec leurs licences.
- ⚠️ Importe seulement ce que tu as le droit d'utiliser, et respecte les conditions des sites.

### Lecteur de musique et Effets Studio

| Extension | Ce qu'elle fait |
| --- | --- |
| 🎵 **[Lecteur de musique 1.0.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-lecteur-musique-1.0.0.betterpad)** | Lecture/pause, suivant, précédent pour Spotify, Deezer, YouTube Music, le lecteur Windows… sans compte. Le morceau en cours s'affiche sur le bouton (Spotify). « Nouvelle chanson » pour tes automatisations. |
| ✨ **[Effets Studio 1.0.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-effets-studio-1.0.0.betterpad)** | Huit effets pour l'éditeur : Radio, Téléphone, Robot, Mégaphone, Écho, Saturation, À l'envers, Plus fort. Sélectionne un passage, puis « Effets… ». |

## 🧪 Vitrines de capacités

Tout le reste : des extensions qui marchent, mais que je présente comme des vitrines de ce qu'une extension peut faire. Utiles au quotidien pour certaines, et pour t'inspirer si tu veux créer les tiennes.

| Extension | Ce qu'elle montre |
| --- | --- |
| 💬 **[Chat Twitch 1.1.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-chat-twitch-1.1.0.betterpad)** | Ton chat joue tes sons avec `!son nom`, seulement depuis le dossier que tu autorises, avec des pauses. Des sons pour les abonnements, les raids et les bits. Aucun compte ni mot de passe : elle lit seulement le chat. |
| 🎬 **[OBS Studio 1.1.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-obs-studio-1.1.0.betterpad)** | Change de scène, lance ou coupe le stream et l'enregistrement, coupe le micro, sauve le replay, depuis BetterPad, le pad et la barre gaming. Les boutons montrent l'état d'OBS, et tes automatisations peuvent réagir à OBS. Dans OBS : Outils › Paramètres du serveur WebSocket. *Essayée avec un faux OBS.* |
| 🤖 **[Streamer.bot 1.0.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-streamer-bot-1.0.0.betterpad)** | Lance tes actions Streamer.bot (un bouton par action) et utilise ses événements Twitch et YouTube (follow, abonnement, raid, bits, points de chaîne, super chat…) dans tes automatisations. Dans Streamer.bot : Servers/Clients › WebSocket Server › Start. |
| ⏱️ **[Minuteur 1.4.2](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-minuteur-1.4.2.betterpad)** | Un minuteur à la seconde qui joue le son choisi à la fin. Une grande page de compte à rebours, aussi sur le téléphone, et plusieurs boutons réglés sur des durées différentes. |
| 📊 **[Tableau de bord 1.4.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-tableau-de-bord-1.4.0.betterpad)** | Tes sons les plus joués du jour, tes sons épinglés et des contrôles rapides. « Rejouer le dernier son » et « Parler par-dessus » : maintiens le bouton, les sons baissent. |
| 🎚️ **[Profils de mixage 1.0.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-profils-mixage-1.0.0.betterpad)** | Enregistre ton mixage (volume de chaque appli, ta voix, ce qui est coupé ou envoyé) sous un nom, et rappelle-le d'un bouton : « Jeu », « Discussion », « Musique »… |
| 🎮 **[Événements de jeu 1.0.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-evenements-jeu-1.0.0.betterpad)** | Joue un son quand un mot apparaît dans le journal d'un jeu (victoire, défaite, kill…). Jusqu'à 6 événements. Marche avec les jeux qui écrivent dans un fichier texte. |
| 🎲 **[Taverne RPG 1.0.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-taverne-rpg-1.0.0.betterpad)** | Une identité visuelle à elle : boutons hexagonaux dorés, page parchemin, dés (d4 à d20) avec le résultat sur le bouton, sons d'ambiance. Sur le PC, le pad et la barre gaming. |
| 🎛️ **[Table de mixage tactile 1.0.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-table-mixage-1.0.0.betterpad)** | Une interface entièrement dessinée par l'extension (HTML) sur la tablette ou le téléphone. BetterPad a maintenant sa propre table de mixage dans le pad : celle-ci sert d'exemple. |
| 🔀 **[Son au hasard 1.1.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-extension-son-au-hasard-1.1.0.betterpad)** | La plus petite extension possible : un bouton qui joue un son pris au hasard, ou un favori au hasard (BetterPad 0.89.0). |

<table>
<tr><td width="50%"><img alt="Chat Twitch" src="assets/gallery/fr/BP-Twitch-FR.gif"></td><td width="50%"><img alt="Parler par-dessus (Tableau de bord)" src="assets/gallery/fr/BP-Talk-FR.gif"></td></tr>
</table>

<table>
<tr><td width="50%"><img alt="Taverne RPG" src="assets/gallery/fr/BP-Tavern-FR.gif"></td><td width="50%"><img alt="Effets Studio" src="assets/gallery/fr/BP-Extensions-FR.gif"></td></tr>
</table>

<sub>Animations de démonstration : l'interface réelle peut un peu différer.</sub>

## Créer tes extensions

👉 **[Télécharger le kit de création 4.14.0](https://github.com/sophiebou63-byte/BetterPad/releases/download/extensions/BetterPad-kit-extensions-4.14.0.zip)** (236 Ko)

Les extensions se créent en **C# (.NET 10, Windows)**, sans accès au code de BetterPad. Le kit contient :
- `outil\BetterPad.Extensions.dll` : ce que ton extension utilise pour parler à BetterPad.
- `outil\BetterPadKit.exe` : **new** crée un projet, **lab** l'essaie dans un faux BetterPad (sans micro, sans rien toucher chez toi), **pack** crée le fichier `.betterpad` à partager.
- `documentation\extensions.md` : toute la documentation, avec des exemples.
- `exemples\` : le code des extensions de cette page (sauf Téléchargement et Navigateur), à compiler et à modifier.

```
BetterPadKit new MonExtension mon-extension
cd MonExtension && dotnet build -c Release -o sortie
copy extension.json sortie\
BetterPadKit lab sortie
BetterPadKit pack sortie MonExtension.betterpad
```

Ce qu'une extension peut faire : boutons et pages dans BetterPad, sur le pad et dans la barre gaming (avec leur état, leur image, leurs couleurs, des réglages par bouton, des gestes) ; jouer, arrêter et ranger les sons ; régler le mixeur ; envoyer du son en direct ; déclencher tes automatisations ; proposer des services aux autres extensions ; avoir ses réglages et ses raccourcis. Les extensions d'autres personnes tournent à part : une erreur ne fait pas tomber BetterPad.

Une extension que tu crées n'est pas signée par SB : BetterPad le signale et demande confirmation à l'installation.
