# Extensions BetterPad (version test)

> 🧪 **Système tout nouveau, en test.** Les extensions arrivent avec BetterPad **0.50.0**, une version test. Rien n'est garanti : ce système peut changer, ou ne pas être continué. Si tu préfères ne prendre aucun risque, la [0.46.0](https://github.com/sophiebou63-byte/BetterPad/releases/tag/v0.46.0), sans extensions, reste disponible.

Une extension ajoute une fonction à BetterPad. C'est un fichier `.betterpad` : **glisse-le dans la fenêtre de BetterPad**, ou va dans **Paramètres › Extensions › Ajouter une extension**. BetterPad te montre son nom, son auteur et sa taille, et te demande toujours de confirmer.

- Les extensions **officielles** sont signées par SB. Les autres sont signalées : une extension est un programme, avec les mêmes droits que BetterPad sur ton PC. Installe seulement ce en quoi tu as confiance.
- Dans **Paramètres › Extensions**, tu peux activer, désactiver ou retirer chaque extension, régler ses options et donner un **raccourci clavier** à ses boutons. Ces raccourcis marchent partout, même en jeu.
- Une extension qui plante ne fait pas tomber BetterPad : son problème s'affiche dans sa carte.

## Les extensions officielles

### 🌐 Téléchargement · [télécharger](https://github.com/sophiebou63-byte/BetterPad/releases/download/v0.50.0/BetterPad-extension-telechargement-1.0.1.betterpad) (130 Mo)
Importe l'audio d'une vidéo (YouTube, X, TikTok, Twitch, SoundCloud…) **en MP3, directement dans un dossier de BetterPad**.
- **Dans BetterPad :** carte « Télécharger un son » sur l'accueil. Colle le lien, choisis le dossier, et le son arrive, prêt à être édité.
- **Dans ton navigateur :** clique une fois sur « Ajouter au navigateur » et suis les 4 étapes affichées (Chrome, Brave ou Edge). Ensuite : **clic droit sur une vidéo › Importer dans BetterPad ›** Téléchargements ou un de tes dossiers. Option « Ouvrir dans l'éditeur ».
- Si le dossier choisi est relié à ton PC, le MP3 va dans ce dossier. Sinon, il va dans `Téléchargements\BetterPad`. Le son apparaît toujours dans le bon dossier de l'appli.
- Seuls les liens de sites connus sont acceptés, et les outils inclus sont vérifiés avant chaque téléchargement. Outils tiers inclus : yt-dlp, Deno et FFmpeg (LGPL), avec leurs licences.
- ⚠️ Importe seulement ce que tu as le droit d'utiliser, et respecte les conditions des sites.

### 💬 Chat Twitch · [télécharger](https://github.com/sophiebou63-byte/BetterPad/releases/download/v0.50.0/BetterPad-extension-chat-twitch-1.0.0.betterpad)
Ton chat Twitch joue tes sons. **Aucun compte ni mot de passe** : l'extension lit seulement le chat.
- Réglages : le nom de ta chaîne, puis le **dossier de sons autorisés** (le chat ne peut jouer que ceux-là).
- Dans le chat : `!son nom du son` (la commande se change). Les majuscules et les accents ne comptent pas.
- Qui peut l'utiliser : tout le monde, abonnés/VIP/modos, ou modos seulement. Pause entre deux sons, et pause par personne.
- Un son pour les **abonnements**, les **raids** et les **bits** (à partir du nombre de bits que tu choisis).
- Un bouton, avec son raccourci, pour couper ou réactiver le chat en direct.

### 🎮 Événements de jeu · [télécharger](https://github.com/sophiebou63-byte/BetterPad/releases/download/v0.50.0/BetterPad-extension-evenements-jeu-1.0.0.betterpad)
Joue un son quand **un mot apparaît dans le journal d'un jeu** : victoire, défaite, kill…
- Choisis le fichier journal du jeu (un fichier texte, souvent un `.log` dans le dossier du jeu ou de ses documents).
- Jusqu'à **6 paires « mot → son »**, par exemple « Victory » → applaudissements. Les majuscules ne comptent pas.
- Seules les nouvelles lignes comptent. Pause minimum entre deux sons, raccourci pour rejouer le dernier événement, bouton pour couper.
- Marche avec les jeux qui écrivent ce qui se passe dans un fichier texte.

### 🎲 Son au hasard · [télécharger](https://github.com/sophiebou63-byte/BetterPad/releases/download/v0.50.0/BetterPad-extension-son-au-hasard-1.0.1.betterpad)
Petit exemple : un bouton qui joue un son pris au hasard dans ta bibliothèque. Donne-lui un raccourci pour l'utiliser en jeu.

## Créer tes extensions

Les extensions se créent en C# avec un **kit public** (`BetterPad.Extensions.dll`), sans accès au code de BetterPad. Une extension peut jouer, arrêter et régler les sons, savoir ce qui joue, ranger les sons et les dossiers (sans jamais supprimer de fichier), avoir ses réglages et ses raccourcis, et agir en arrière-plan (chat, jeu, minuteur). Le kit et sa documentation seront partagés quand le système sera stabilisé.
