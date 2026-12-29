# Changements

[🇬🇧 English version](CHANGELOG.md)

Toute l'histoire de l'appli, de la plus récente à la toute première version. Beaucoup de ces versions ne sont jamais parues ici : leurs notes sont gardées pour montrer son évolution. Jusqu'à la 0.30, elle s'appelait MicroLive.

| Mois | Version | Étape |
| --- | --- | --- |
| Novembre 2026 | 0.1 | Premier prototype |
| Novembre 2026 | 0.3.2 | Son propre moteur audio |
| Novembre 2026 | 0.4 → 0.9 | Soundboard, enregistrement, éditeur, derniers instants |
| Décembre 2026 | 0.24.5 | Pad et studio sur téléphone déjà en place |
| Décembre 2026 | 0.31.0 | MicroLive devient BetterPad |
| Décembre 2026 | 0.43.0 | Mode gaming, mixeur et éditeur à plusieurs pistes |
| Décembre 2026 | 0.50.0 | Les extensions |
| Décembre 2026 | 0.81.0 | Onglet Voix, enchaînements, automatisations, effets de voix, kit d’extensions |
| Décembre 2026 | 0.89.0 | Pad sur plusieurs appareils, gestes, fiabilité |
| Décembre 2026 | 0.93.0 | Pad plus léger, suppression complète, fichiers protégés |
| Décembre 2026 | 0.94.0 | Navigateur anti-pub, import en jeu, raccourcis à remplacer |
| Décembre 2026 | 0.96.0 | Son du navigateur dans le micro, mises à jour d’extensions |
| Décembre 2026 | 0.97.1 | Mode gaming toujours devant, suppression réparée |
| Décembre 2026 | Bêta 6 | Tout se personnalise |
| Décembre 2026 | 0.97.2 | Dossiers débranchés, annuler fiable |
| Décembre 2026 | Bêta 11 | Placement libre, blocs à cacher, styles complets |
| Décembre 2026 | 0.98.1 | La bêta devient la version officielle |

**Aller à :** [le pad, 0.17 à 0.27](#pad) · [les débuts, 0.1 à 0.14](#debuts)

## 0.98.1 · La bêta devient la version officielle

> Une seule BetterPad à partir de maintenant. Tout ce que les bêtas ont apporté est dedans, et l'installateur remplace la stable et la bêta en gardant tes sons, tes réglages et ton apparence. La 0.98.0 n'est jamais parue seule.

**Son**
- **Casque absent :** « Micro et moi » ne part plus dans le micro si la sortie choisie manque.
- **Tout arrêter :** un son encore en préparation ne démarre plus après. Arrêter un seul son l'arrête aussi dans ton casque.
- **Volume demandé par une extension ou l'API locale :** il s'applique maintenant aussi dans le micro.

**Dossiers reliés**
- **Un son déplacé puis retrouvé** joue le bon fichier, même si un autre a repris son ancien nom.
- **Un dossier relié ailleurs pendant que des fichiers attendent :** BetterPad demande avant de les y envoyer.
- **Un son retiré pendant que son disque est débranché** ne revient plus.

**Extensions et automatisations**
- Une extension désactivée le reste, et l'arrêter pendant son démarrage l'arrête vraiment.
- Chaque durée d'inactivité part à son heure : 2 et 15 minutes ne partent plus ensemble.
- Un effet vocal à 0 % est appliqué. Dans tes anciennes automatisations, un 0 devient une case vide, qui garde le dosage en cours : retape 0 si tu voulais vraiment 0 %.

## Bêta 11 · Place tout où tu veux

> Une bêta, à côté de la stable 0.97.2. Les Bêtas 7 à 10 ne sont jamais parues seules.

- **Place tout où tu veux** : menu, dossiers, mixeur, lecteur, onglets, logo, boutons du haut. Chaque bloc se déplace et s'agrandit à la souris.
- **Cache ce qui ne te sert pas** : un menu, un bouton, un bloc, une page des paramètres. Trois affichages prêts : Tout, Simple, Que les sons.
- **Des styles complets** : un clic garde les couleurs, les images, les icônes, le placement et la barre gaming. « Mettre à jour » y ajoute tes derniers changements.
- **Une barre gaming plus soignée** : des coins propres, et une deuxième image quand un bouton est activé.
- **Plus légère** : elle s'ouvre plus vite et prend environ 30 % de mémoire en moins, d'après mes mesures.
- **Disque débranché ?** Un son rangé dans un dossier relié absent attend, et son fichier suit quand le dossier revient.
- **Annuler, en confiance**, dans l'appli et dans le studio, avec un message si le disque refuse d'enregistrer.

## 0.97.2 · Dossiers débranchés, annuler fiable

**Dossiers reliés**
- **Dossier absent du PC (disque débranché) :** un son rangé dedans attend. Son fichier reste à sa place et suit quand le dossier revient, même après avoir fermé BetterPad.
- **Un fichier remplacé par un autre de même taille et de même date** est maintenant remarqué. « Actualiser » relit vraiment chaque fichier : c'est un peu plus long sur les gros dossiers.
- **Un fichier illisible :** un message le dit, et rien ne bouge.

**Annuler**
- Un son retiré, ajouté de nouveau, puis Annuler : tes réglages reviennent sur le son déjà là, sans doublon. Son image, ses boutons du pad et tes automatisations suivent.
- Un ajout refusé par le disque ne laisse plus de trace dans Annuler.

**Navigateur 2.5.1**

- Reprends là où tu t'étais arrêté : tes onglets reviennent à l'ouverture. Historique, adresses proposées, recherche dans la page, zoom par site et plein écran. Une fenêtre privée reste toujours dans BetterPad, et effacer les données ne touche que le mode d'où tu le demandes.
- **Téléchargement 1.1.1** : chaque fenêtre montre son propre téléchargement.

## Bêta 6 · Tout se personnalise

> Une bêta, à côté de la stable 0.97.1.

- **Le studio** : couleurs, formes, police, logo, icônes, images en fond, placement et barre gaming, avec neuf styles prêts et le partage de ton style.
- **Les mêmes fichiers que ta BetterPad habituelle** : sons, dossiers, raccourcis, réglages et extensions. Une copie est faite avant, et tu peux changer d'avis.
- **Glisse-dépose tes images** sur un bouton, un onglet, le logo ou le fond, dans l'appli et dans la barre gaming.
- **Tes extensions se personnalisent** : icône, nom, ordre et place de leur menu. Elles peuvent prendre les couleurs de l'appli.
- **Remets d'origine une seule partie** : couleurs, images, barre gaming… Le reste ne bouge pas.
- **Plus lisible** : noms entiers dans un menu étroit, textes nets sur une image.

**Navigateur 2.4.1**

- Les onglets répondent de nouveau à chaque clic : changer de page, fermer, menu du clic droit.
- Une vidéo continue quand tu ouvres ou regardes un autre onglet.
- Clic droit sur un lien : « Ouvrir dans un nouvel onglet ».

## 0.97.1 · Suppression réparée

- **Un son dont le fichier d'origine a changé sur le PC peut de nouveau être supprimé en entier.** BetterPad te prévient que le fichier a changé, puis met sa version actuelle à la corbeille.
- Un son retiré ne revient plus tout seul depuis un dossier relié.

## 0.97.0 · Mode gaming toujours devant

> Jamais parue seule : tout est dans la 0.97.1.

- **Il revient devant tout de suite** quand le jeu ou un autre programme le recouvre : moins d'une demi-seconde, au lieu de deux secondes.
- La barre de lecture aussi, et même quand une liste ou un menu est ouvert.
- Un jeu en plein écran exclusif le cache toujours : passe le jeu en « sans bordure ».

## 0.96.0 · Le son du navigateur dans le micro

> Essayé avec du vrai son, pas encore avec un ami au bout.

**Le son d'une extension dans le micro**
- **Navigateur 2.4.0 : un bouton « Micro »** envoie son son dans ton micro en un clic, sans démarrer la diffusion de tes applis. Aussi pour la barre gaming, le pad et un raccourci.
- Sa tranche dans le mixeur : volume, muet, envoi. Coupé à chaque démarrage ; « Tout arrêter », désactiver ou fermer l'extension le coupe.
- API 4.15 pour les créateurs d'extensions.

## 0.95.0 · Mises à jour d'extensions et onglets en veille

> Jamais parue seule : tout est dans la 0.96.0.

- Les mises à jour d'extensions déjà téléchargées sont repérées, et la version d'avant peut être remise.
- La place prise par chaque extension est affichée. Une extension officielle n'accepte jamais une mise à jour non signée.
- Dossiers reliés : un nouveau fichier est annoncé tout de suite, avec un encart d'avancement.
- Navigateur : un onglet caché et sans son est mis en veille après 15 minutes.

## 0.94.0 · Navigateur anti-pub, import en jeu et raccourcis à remplacer

> Le Navigateur et l'import ont été testés avec de vraies vidéos, mais pas dans un vrai jeu.

**Raccourcis**
- **Raccourci déjà utilisé : BetterPad dit par quoi, et propose de le remplacer.** « Ctrl+F7 est déjà utilisé par : le son « Klaxon » » : « Remplacer » le retire de l'ancien et le donne au nouveau.
- Valable pour les sons, les extraits, l'enregistrement, « Tout arrêter », le mode gaming, la diffusion, les derniers instants, les extensions, et depuis le pad.
- Combinaison tenue par un autre programme du PC : BetterPad le dit, et tu peux la garder quand même.
- Les raccourcis des extensions n'étaient pas vérifiés : deux actions pouvaient avoir la même touche. Corrigé.
- Un raccourci « Tout arrêter » ou « mode gaming » refusé restait en place et empêchait ensuite d'enregistrer tous les autres réglages. Corrigé.

**Dossiers reliés**
- Un dossier relié à un partage réseau absent pouvait figer BetterPad plusieurs secondes. Il est maintenant vérifié à part, sans gêner la fenêtre.

**Extensions**
- Une extension peut suivre les couleurs de BetterPad, celles du bureau et celles du mode gaming, et changer en direct.
- Une extension officielle peut demander à tourner dans un programme à part. C'est le cas du Navigateur.
- **Nouvelle extension officielle : Navigateur 2.2.0.** **Téléchargement 1.1.0** marche en mode gaming, et main dans la main avec le Navigateur.

## 0.93.0 · Pad plus léger, suppression complète et fichiers protégés

> Regroupe le travail fait depuis la 0.89.0. Le pad a été testé dans un navigateur, pas sur un vrai téléphone.

**Pad (téléphone et tablette)**
- **Beaucoup plus léger.** Dès qu'un son jouait, la page redessinait tous les boutons 60 fois par seconde. Dans un navigateur ralenti pour imiter un téléphone, elle occupait 97 % du processeur, contre moins de 4 % maintenant. L'aspect ne change pas.
- Jouer un son ne refait plus toute la page, changer une image ne fait plus retélécharger toutes les autres, et un téléphone en veille ne ralentit plus les autres.
- **Bouton d'extension maintenu à plusieurs doigts**, ou sur deux appareils : l'effet dure jusqu'au dernier doigt levé.

**Fichiers et suppression**
- **« Tout supprimer »** est proposé partout : fenêtre du PC, éditeur, barre gaming et pad. La copie de BetterPad, ses anciennes versions et ton fichier d'origine partent ensemble à la corbeille de Windows. Si ton fichier d'origine doit partir, BetterPad demande d'abord et montre son emplacement.
- **Clic droit sur un dossier** : « Supprimer le dossier et ses sons… ».
- **Fichiers que plus aucun son n'utilise** (Paramètres › Fichiers des sons) : tu vois les copies oubliées et tu peux les mettre à la corbeille. Rien ne part sans ton accord.
- **PC éteint en plein milieu** d'une suppression ou d'un enregistrement : BetterPad récupère le fichier au démarrage suivant.
- **Sons longs** : la place prise sur le disque est affichée, avec une limite au choix (2 à 50 Go) et un bouton « Vider maintenant ». Supprimer un son long libère aussi sa copie préparée.
- **Fichier verrouillé par un autre logiciel** pendant un rangement : BetterPad réessaie tout seul. Si un enregistrement est refusé (disque plein), tout revient comme avant.
- Supprimer plusieurs sons : le compte rendu sépare ce qui est retiré, mis à la corbeille, gardé ou en échec.

**Mode gaming**
- **Source des derniers instants**, directement depuis la barre : PC et micro, PC seul, ou les applications de ton choix.
- **Ordre des boutons de la barre** : clic droit sur la barre, puis les flèches.
- Bouton **Protection de la voix** dans la barre.
- Chaque ouverture du mode gaming laissait une fenêtre entière en mémoire. Corrigé.

**Appli**
- **Plantage corrigé** en lisant ou reprenant un extrait qui avait un point d'écoute.
- Le lecteur d'extraits et le lecteur intégré partagent maintenant la même pause et la même position.
- **Accueil** : glisse un bouton sur un autre pour changer l'ordre.
- **Éditeur** : la corbeille ouvre de nouveau son menu sur le bureau, et tous les boutons restent visibles dans une petite fenêtre.

## 0.89.0 · Pad sur plusieurs appareils, gestes et fiabilité

> Regroupe le travail fait depuis la 0.81.0. Le pad a été testé dans un navigateur simulé, pas sur un vrai téléphone.

**Pad (téléphone et tablette)**
- **Plusieurs appareils sur le même pad** : les changements sur des boutons différents sont réunis. Si deux appareils modifient le même bouton, ou le déplacent à deux endroits, le pad te prévient.
- **Hors connexion** : une modification est gardée sur le téléphone tout de suite et part à la reconnexion. Si le téléphone ne peut pas la garder, le pad le dit.
- **Gestes dans les micro-dossiers** : les boutons d'extension y comprennent aussi le double appui, l'appui long, le glisser, la répétition et le maintien.
- **« Demander de confirmer »** couvre maintenant tous les gestes et le menu « Déclencher » : rien ne part avant ton accord, et l'accord ne vaut que pour la commande que tu as vue.
- **« Tout arrêter »** arrête aussi les enchaînements (même pendant une pause) et les appuis encore en attente. Réappuyer sur un enchaînement en cours l'arrête.
- **Enchaînements** : les actions d'extensions sont de retour dans la liste, chaque étape attend que son son soit lancé, et une étape dont la cible a disparu est signalée.
- **Boutons maintenus** : deux doigts font deux appuis, et une action maintenue est toujours relâchée, même si le dossier se ferme ou si tu quittes la page.
- Bouger un volume ne fait plus renvoyer toute ta bibliothèque par le PC.

**Appli**
- **Menu de gauche** : un clic droit choisit ce qu'il affiche. « Éditeur » en est parti, il est déjà en haut. Les dossiers restent toujours affichés.
- **Éditeur** : un nouveau choix à l'enregistrement, **« Remplacer le son sans garder de sauvegarde »** (l'ancienne version part à la corbeille de Windows). Un effet sur le mélange ne finit plus sur une piste muette. L'historique d'annulation est limité à 768 Mo, et le bouton Annuler indique ce qu'il occupe.
- **Import** : un fichier que Windows ne sait pas lire est refusé au lieu d'être ajouté sans rien dire. L'import des réglages se fait en entier ou pas du tout, et comprend maintenant ton effet de voix et tes préréglages de voix.
- **Derniers instants** : la mémoire prise s'affiche pour la durée choisie (environ 110 Mo pour 10 minutes).

**Extensions**
- **Extensions isolées** : importer un son et ouvrir l'éditeur marchent, les appuis et relâchements arrivent dans l'ordre, les sources audio et tâches terminées sont libérées, et un démarrage raté ne laisse rien tourner.
- **Les mises à jour gardent tes choix** : une extension éteinte reste éteinte, « Isolée » est gardé, et l'ancienne version revient si la nouvelle ne démarre pas, même plus tard.
- **Nouveau pour les créateurs** (API 4.13) : favoris, proposition de thème, boutons dans la barre du haut, le mixeur, l'onglet Voix et sur les cartes des sons, et `"apiMinor"` dans `extension.json`.
- **Minuteur 1.4.2** : la durée affichée est celle qui est lancée, sur le PC comme sur le pad, et 0 min 0 s ne sonne plus. **Son au hasard 1.1.0** : un favori au hasard.
- **Kit de création 4.13.3** : `new` propose un modèle par usage (bouton, page, page web, effet, service), `check` suit les mêmes règles que BetterPad, et `pack` n'abîme plus l'ancien paquet.

**Corrections**
- En mode « fichiers d'origine », un nouveau son créé dans l'éditeur garde son fichier. Avant, la ligne pouvait se retrouver sans son.
- Deux sons qui partagent le même fichier ne changent plus ensemble quand tu en modifies un.

## 0.81.0 · Onglet Voix, enchaînements, mixeur Windows, effets de voix, automatisations et kit d’extensions

> Regroupe le travail fait depuis la 0.50.0 (remplace la 0.78.0). **Tout n'a pas été entièrement testé.** Les nouveautés du pad (table de mixage et son panneau de réglages, faders, enchaînements, boutons d'effet, confirmations, gestes, pages d'extensions) ont surtout été survolées pendant les tests, dans un navigateur plutôt que sur un vrai téléphone. Les effets de voix n'ont pas encore été essayés avec un vrai micro. Si quelque chose cloche, [dis-le-moi](https://github.com/sophiebou63-byte/BetterPad/issues/new/choose).

**Mixage et voix**
- **Onglet Voix** : le volume de ta voix avec son niveau en direct, un bouton pour la couper, les effets et leur dosage, tes réglages de voix enregistrés et la priorité à ta voix.
- **« Micro / Windows » dans chaque mixeur** (appli, mode gaming, pad) : « Windows » règle le vrai volume de chaque appli chez toi, comme le mélangeur de volume de Windows.
- **Effets sur ta voix** : robot, écho, radio, voix grave, voix aiguë, avec un dosage. Réglage dans Mixage › Effet sur ma voix. Ils demandent d'installer le nouveau moteur (Paramètres › Micro et sortie › Installer le moteur). Ta voix redevient normale dès que BetterPad s'arrête.
- **Écoute « pour moi seulement »** : un son peut jouer seulement dans ton casque, ou sur la sortie de ton choix, sans passer dans le micro.

**Pad (téléphone et tablette)**
- **Table de mixage plein écran**, et des **boutons « fader »** à poser entre tes boutons, à la taille que tu veux.
- **Nouveaux types de page** : « Table de mixage » (le mixeur avec son panneau de réglages : volume envoyé au micro, gain automatique, priorités, effet, démarrer/arrêter la diffusion) et « Ma voix et ses effets ».
- **Boutons d'effet de voix** : un appui active l'effet, un deuxième le coupe.
- **Boutons « Enchaînement », sans programmer** : un seul appui joue plusieurs sons, actions, effets et pauses à la suite. Les étapes se choisissent dans des listes.
- **« Demander de confirmer »** sur un bouton : il faut le toucher deux fois. Pratique pour « Tout arrêter ».
- Les extensions peuvent avoir **leurs pages et leurs boutons** sur le pad.

**Mode gaming**
- **Choisis les boutons de la barre** d'un clic droit, y compris ceux des extensions.
- Un bouton de la barre ouvre les **effets sur ta voix**.
- Barre redimensionnable (même en colonne), panneau qui s'élargit et s'allonge par ses bords, mixeur dans sa propre fenêtre qui se réduit entièrement, barre de lecture flottante.

**Automatisations** (Paramètres › Automatisations)
- « Quand… alors… » : quand un son démarre ou se termine, quand la diffusion ou l'enregistrement commence, quand un **événement Windows** arrive (casque branché, jeu lancé ou fermé, heure précise, absence, fichier arrivé dans un dossier…) ou quand une extension le signale.
- Alors : jouer un son, régler un volume avec fondu, attendre, couper une appli, changer l'effet de voix, lancer une action d'extension… avec des conditions **« si / sinon »**.

**Éditeur**
- **Sons de plus de 10 minutes**, lus sans tout charger en mémoire.
- À l'enregistrement, **choisis le dossier**. Un dossier relié à ton PC reçoit aussi le fichier.

**En arrière-plan**
- Fermer la fenêtre laisse **BetterPad près de l'horloge** : sons, raccourcis, pad et automatisations continuent. Clic droit sur l'icône › Quitter pour le fermer, même quand la fenêtre est réduite (réglable dans Paramètres › Démarrage).
- Les « Derniers instants » prennent **deux fois moins de mémoire** (10 minutes : 115 Mo au lieu de 230 Mo).

**Extensions**
- Bien plus de possibilités : pages, boutons qui montrent un état, pad, barre gaming, automatisations, mixeur, sons en direct, gestes sur le pad, et **tâches longues** affichées en bas à droite avec leur progression et un bouton pour les arrêter.
- Les extensions non officielles tournent à part : si l'une plante, BetterPad continue. Une mise à jour d'extension qui ne démarre pas revient à la version d'avant.
- **Le kit de création d'extensions est disponible.**
- **API locale v2** : une clé par programme (lecture seule possible), événements en direct, mixeur, automatisations, et « importer un lien » avec l'extension Téléchargement.

**Corrections**
- « Remplacer » dans l'éditeur marche aussi pour tes enregistrements rangés hors de la bibliothèque. Si un enregistrement échoue, une fenêtre le dit clairement.
- Mode gaming : « Derniers instants » ne crée plus deux fichiers quand tu choisis la durée puis cliques sur le bouton.

## 0.50.0 · Version test : les extensions

> 🧪 Version test. Système tout nouveau, sans garantie de continuité.

- **Extensions** : glisse un fichier `.betterpad` dans BetterPad pour ajouter une fonction. Activer, désactiver, retirer et régler chaque extension dans Paramètres › Extensions. Les extensions officielles sont signées. Voir [les extensions](EXTENSIONS.fr.md).
- **Raccourcis clavier pour les boutons d'extension**, qui marchent partout, même en jeu.
- **Extensions officielles** : Téléchargement (l'audio d'une vidéo en MP3, avec clic droit dans le navigateur), Chat Twitch, Événements de jeu, Son au hasard.
- **API locale** (Paramètres › Télécommande › API locale) : un outil de ce PC, par exemple un Stream Deck, peut jouer tes sons. Elle ne marche que depuis ce PC, avec un jeton.

## 0.46.0 · Les extraits toujours sous la main

- **Le gestionnaire d’extraits est toujours visible dans les deux éditeurs**, même sans extrait ou dans une petite fenêtre. Un extrait garde un passage sans modifier le son ni créer de fichier.
- **Sections repliables dans l’éditeur gaming** : clique sur un titre pour gagner de la place. BetterPad retient ton choix.
- Correction : la liste « Ajouter un son » se ferme quand tu cliques à côté.

## 0.45.0 · L’éditeur et le mixeur gaming se réduisent en icône *(jamais parue ici)*

- **Réduis l’éditeur ou le mixeur gaming en petite icône**, et rouvre-le d’un clic.
- **Gestionnaire d’extraits dans l’éditeur**, comme sur le pad : diffuser, régler sur la sélection, raccourci, boucle, renommer ou en faire un son.
- L’éditeur gaming a le même cadre arrondi que la barre. Les curseurs de volume du pad sont plus longs sur grand écran.

## 0.44.0 · Le mixeur et tes extraits en mode gaming *(jamais parue ici)*

- **Le mixeur des applis s’ouvre dans sa propre fenêtre en mode gaming**, sans cacher la barre.
- **Tes extraits sont dans la liste des dossiers du mode gaming**, avec leurs raccourcis.
- **Un trait avance sur l’onde** pendant la diffusion d’un passage.
- Correction : la liste des dossiers, les réglages et les menus du mode gaming ne se referment plus tout seuls.
- Correction : la taille de l’interface change quand tu lâches le curseur, plus pendant que tu le déplaces.
- La recherche du mode gaming prend le clavier de façon plus fiable.

## 0.43.1 · Réglages protégés et menus réparés

- **Correction : les menus ouverts avec le bouton « ⋯ » affichaient des carrés à la place du texte.**
- Ouvrir une ancienne version n’efface plus ton interface, tes couleurs ni tes réglages du mode gaming.
- Si Windows lance encore une ancienne version au démarrage, BetterPad la remplace par celle-ci.
- Un message te prévient quand une ancienne version est déjà ouverte.

## 0.43.0 · Faire le tri et glisser des sons sans quitter le jeu

- **Clic droit sur un son en mode gaming** : l’écouter, l’éditer, lui donner un raccourci, le renommer, le déplacer ou le supprimer.
- **Glisse un son** du panneau gaming sur une piste de son éditeur.
- **Supprime une capture ratée** directement depuis l’éditeur du mode gaming. Aussi sur le pad, depuis le Studio ou le menu d’un bouton.
- BetterPad demande toujours avant. Les fichiers supprimés vont dans la corbeille de Windows.

## 0.42.1 · Un crayon sur la barre mini *(jamais parue ici)*

- La barre mini du mode gaming a un crayon qui ouvre ta dernière capture dans l’éditeur. Un point s’y allume quand elle est prête.

## 0.42.0 · Accueil plus joli et mode gaming plus visible

- **Outils de l'accueil redessinés**, assortis à l'interface. Chaque carte montre son état : arrêtée, en direct, ou temps d'enregistrement.
- Le **mode gaming** a sa carte sur l'accueil et un bouton bien visible en haut.
- « Derniers instants » montre sa mémoire qui se remplit.
- Dans une petite fenêtre, tous les onglets restent visibles.
- Guide, bulles de première visite et loupe à jour avec tout ce qui est arrivé depuis la 0.38.

## 0.41.0 · Diffuser un passage sans l'enregistrer *(jamais parue ici)*

- **Diffuser la sélection** depuis l'éditeur : le passage choisi part dans ton micro tel que tu l'entends, sans créer de fichier. Aussi sur le pad.
- En mode gaming, « Éditer le dernier » ouvre le moment que tu viens de capturer.
- **Taille au choix** pour la barre, le panneau et l’éditeur du mode gaming : tire leur coin.
- Barre mini en icônes : enregistrer, diffuser, lecture/pause et arrêt.
- Créer un extrait directement depuis l'éditeur.
- Le mixeur à droite se replie (interface Néon).
- Pad : rogne un bloc au doigt, sans que la vue bouge.

## 0.40.0 · Un vrai studio sur ton téléphone *(jamais parue ici)*

- Studio du pad : **ajoute des sons pendant le montage** et superpose jusqu’à 8 pistes.
- Rétablir, garder la sélection et rogner les blocs.
- Sur téléphone, les actions utiles restent sous le pouce. Sur PC, des raccourcis clavier.
- À l’enregistrement, le pad demande quoi faire des silences entre les blocs.
- Correction : en anglais, le bouton pour enregistrer le montage s’appelait « Record ».

## 0.39.0 · Mode gaming et couleurs *(jamais parue ici)*

- **Mode gaming** : une barre devant les jeux en fenêtre ou sans bordure, avec derniers instants, enregistrement, diffusion, arrêt et éditeur.
- Panneau complet : recherche, dossiers, favoris, mode compact, opacité et mixage.
- Un clic sur la barre ne fait pas sortir du jeu. BetterPad ne s’injecte dans aucun jeu.
- **Nuancier** : une couleur pour l’appli, une autre pour le mode gaming. Treize toutes prêtes, ou la tienne.
- Correction : la molette pouvait baisser une voix réglée au-dessus de 150 %.

## 0.38.0 · Des dossiers sous contrôle, et changement de micro *(jamais parue ici)*

- **Dossiers reliés** : rien ne s’ajoute sans ton accord. « Actualiser » propose les nouveaux fichiers : tout ajouter, ou choisir un par un.
- **Change de micro** en un clic, même pendant la diffusion.
- Première ouverture : BetterPad propose de préparer ton micro.
- Volume dans ton casque : baisse ce que tu entends, sans rien changer pour tes amis.
- Menu des dossiers plus clair, et de la place après la fin d’un son dans l’éditeur.
- Corrections : un disque débranché ne fait plus croire que des sons sont supprimés ; un fichier remplacé sur le PC est maintenant mis à jour dans BetterPad.

## 0.37.0 · Éditeur à côté de l'appli et listes à ta façon

- L'**éditeur** s'ouvre à côté de l'appli et s'accroche à son bord comme une pièce de puzzle. BetterPad reste utilisable pendant que tu montes.
- Glisse un son de BetterPad ou un fichier audio du PC directement sur une piste.
- Rogner laisse le bloc en place, pour l'ajuster autant de fois que tu veux. Avant d'enregistrer, BetterPad demande quoi faire d'un silence entre deux blocs.
- Les boutons d'écoute deviennent Pause ; nouveaux boutons « Depuis le début » et « Arrêter ».
- **Choisis les dossiers à afficher** depuis la colonne Dossier, et donne une couleur à chaque dossier.
- Les colonnes de l'accueil se choisissent, se déplacent et s'élargissent, avec des en-têtes plus clairs partout.
- La diffusion peut démarrer sans appli activée ; le mixeur défile avec la molette.
- Corrections : en anglais, une ligne pouvait montrer l'étoile ou le raccourci d'un autre son ; sur les téléphones larges, la barre du haut du pad était coupée.

## 0.36.0 · Interface Néon, mixeur et accueil à onglets

- Nouvelle **interface Néon** (Paramètres › Apparence et langue) : onglets dans la barre du haut, barre latérale repliable, mixeur à côté des sons. Elle est proposée d'office aux nouveaux ; personne d'autre ne change d'interface.
- L'onglet Diffusion devient un **mixeur** : une tranche pour ta voix, tes sons et chaque appli, avec volume, niveau et muet. Le muet coupe seulement dans le micro ; toi, tu entends toujours.
- Retard mesuré et historique du niveau pendant la diffusion.
- **Accueil à onglets** : Favoris, Récents, Ajoutés, Plus utilisés, Extraits.
- Icônes de dossiers en couleur, avec le nombre de sons.
- L'interface illustrée Sakura porte la mention « Projet » : elle n'est pas terminée.

## 0.35.0 · Éditeur à plusieurs pistes *(jamais parue ici)*

- **Jusqu'à 8 pistes** pour superposer des sons et des musiques, chacune avec son volume et son muet.
- **Rogner en tirant le bord d'un bloc** ; tire dans l'autre sens pour récupérer le son.
- Ctrl+clic pour choisir plusieurs blocs : les déplacer, retirer, copier ou leur mettre un fondu ensemble.
- Bouton « Garder la sélection », annuler et rétablir en haut, et un avertissement quand le mélange est trop fort.

## 0.34.0 · Outils d'accueil et aide de première visite *(jamais parue ici)*

- Outils sur l'accueil : diffuser, enregistrer, sauver les dernières 10 s à 1 min, ouvrir l'éditeur. Tu les choisis et les ranges.
- Éditeur accessible depuis toutes les pages, même vide, avec une recherche pour ajouter des sons de ta bibliothèque.
- Un carré à côté d'un son en cours arrête seulement celui-là.
- Colonnes au choix sur la page Extraits.
- Option pour modifier aussi tes fichiers d'origine quand tu renommes ou remplaces un son (désactivée au départ).
- Une confirmation de plus avant de supprimer des fichiers, et de petites aides la première fois que tu ouvres une page.

## 0.33.0 · Page Extraits, annuler et rétablir *(jamais parue ici)*

- **Annuler et rétablir** dans toute l'appli (Ctrl+Z, Ctrl+Y), jusqu'à sa fermeture.
- Nouvelle page **Extraits**, et des extraits en boutons du soundboard sans créer de fichier.
- Éditeur de son mieux rangé.
- Au premier démarrage, choix entre garder des copies ou utiliser tes fichiers.
- Bouton « Mises à jour » qui ouvre la page GitHub. BetterPad ne s'y connecte jamais tout seul.
- Correction : certains choix des Paramètres étaient noirs sur fond sombre.

## 0.32.0 · Loupe d'aide

- **Loupe d'aide** : clique sur un élément entouré pour savoir à quoi il sert. La fiche peut être détachée.
- « Ajoutés récemment » à l'accueil, et de nouvelles pages de guide.
- Corrections : plantage au clic droit sur l'en-tête du tableau ; glisser plusieurs sons choisis les déplace tous.

## 0.31.0 · MicroLive devient BetterPad

- Nouveau nom et nouveau logo. Tes sons et tes réglages sont gardés.
- Colonnes du tableau au choix et déplaçables.
- Relier un dossier ou changer celui des enregistrements propose de copier ou déplacer les fichiers.
- Plusieurs polices, défilement fluide, et le bip de début n'est plus enregistré.

## 0.30.0 · Installateur et fichiers d'origine *(jamais parue ici)*

- Installateur sans droits administrateur.
- Volume, boucle et raccourci directement dans le tableau ; sons à glisser sur les dossiers.
- Choix entre des copies et tes fichiers d'origine.
- Message clair quand le micro n'est pas prêt, et un guide avec chapitres et zoom.

## 0.29.0 · Paramètres, langues et guide *(jamais parue ici)*

- Paramètres rangés en sections, avec export, import et remise par défaut.
- Mode clair, sombre ou comme Windows ; français ou anglais.
- Guide illustré, raccourci pour arrêter tous les sons, et lancement avec Windows.

## 0.28.0 · Dossiers reliés *(jamais parue ici)*

- **Dossiers reliés à ton PC** : les fichiers que tu y ajoutes arrivent tout seuls, sans doublon.
- Copies nommées comme tes sons, et dossier des enregistrements au choix.

<a id="pad"></a>

# MicroLive : le pad grandit (0.17 à 0.27)

## 0.27.0 · Profils du pad

- **Plusieurs pads** au choix (profils) : en créer, copier, renommer. Changer de profil ne supprime rien.
- Recherche du pad réduite à une loupe, dans la ligne des onglets.
- Enregistrements et derniers instants plus propres quand le son est fort.

## 0.26.9 · Dossiers du pad plus faciles à régler

- Ouvrir, déplacer ou supprimer un dossier du pad se trouve en haut de sa fiche, avec un bouton « Réglages » visible.

## 0.26.8 · Petits dossiers sur le pad

- **Range plusieurs boutons dans un dossier** du pad : glisse-les dessus, ouvre-le d’un toucher.
- En supprimant un dossier, choisis de garder ses boutons ou non.

## 0.26.7 · Placement libre sur le pad

- Les boutons se collent à leurs voisins, au quart de case ou au pixel près.
- Barre de défilement du pad masquée, avec un bouton pour la montrer.

## 0.26.6 · Compteur des derniers instants

- Le compteur montre le temps **pas encore sauvé** : sauver 10 secondes les retire du compteur.

## 0.26.5 · Onde corrigée

- Correction d’une partie de l’onde qui manquait à l’écran. Le son n’était pas touché.

## 0.26.4 · Éditeur plus fluide

- Agrandir l’éditeur ne le ralentit plus.
- **Volume d’écoute** et bouton **Pause**, dans l’appli et sur le pad.

## 0.26.3 · Nom du son après édition

- Remplacer un son dans l’éditeur applique aussi le nouveau nom saisi.

## 0.26.2 · Retour au micro classique

- Les sorties virtuelles des 0.26.0 et 0.26.1 sont retirées : trop compliquées. Tout passe de nouveau par ton vrai micro.
- La recherche du pad passe au-dessus des pages.

## 0.26.1 · Choix des micros et recherche sur le pad

- Bouton pour changer de micro ou de sortie sans rester bloqué.
- **Recherche dans toute la bibliothèque depuis le pad.**

## 0.26.0 · Essai de sorties virtuelles séparées

- Essai : la voix seule vers Discord, les sons vers les jeux. Abandonné en 0.26.2.

## 0.25.1 · Raccourci de protection au choix

- La protection de la voix accepte la combinaison de touches que tu veux.

## 0.25.0 · Protection de la voix

- **Coupe ton micro dans une appli (Discord…) pendant certains sons**, grâce à son propre raccourci.
- Réglable depuis le pad, avec un bouton bouclier.

## 0.24.9 · Menu dans le nom des boutons

- Sur le pad, toucher le nom d’un bouton illustré ouvre son menu ; toucher l’image joue le son.

## 0.24.8 · Écouter depuis le pad

- **Écouter un son sur le téléphone** sans l’envoyer dans le micro.
- Choisir quel extrait joue un bouton.

## 0.24.7 · Changer le dossier d’une page

- Changer le dossier d’une page du pad remplace bien ses sons, ou les garde si tu préfères.

## 0.24.6 · Sources de capture depuis le pad

- Choisis sur le pad ce qui est enregistré : PC, applis, micro. Réglages séparés pour l’enregistrement et les derniers instants.

## 0.24.5 · Pad tactile plus fiable

- Un appui ne déclenche plus deux actions à la fois.
- Retirer ou supprimer un son depuis le studio du pad, avec la corbeille de Windows.
- Les extraits se créent seulement quand tu le demandes.

## 0.24.4 · Grandes bibliothèques

- La grille reste légère même avec beaucoup de sons.

## 0.24.3 · Raccourcis toujours actifs

- Les raccourcis marchent pendant un import ou avec l’éditeur ouvert.
- Studio du pad : ton montage est retrouvé après une coupure du Wi-Fi.

## 0.24.2 · Bibliothèque protégée

- **Sauvegarde automatique chaque jour**, et bouton pour restaurer en cas de problème.
- L’envoi à la corbeille ne fige plus l’appli.

## 0.24.1 · Import rapide et doublons

- Import de nombreux fichiers avec barre de progression et bouton Annuler.
- Les fichiers déjà présents sont reconnus, même avec un autre nom.

## 0.24.0 · Appli et pad plus légers

- Plus de petit blocage à chaque son joué.
- Les changements de volume s’entendent tout de suite.
- L’éditeur demande avant d’abandonner un montage.

## 0.23.3 · Défilement plus fluide

- Molette et changement de dossier plus fluides.

## 0.23.2 · Interface plus légère

- L’interface illustrée demande beaucoup moins à la carte graphique.

## 0.23.1 · Navigation sans blocage

- Changer de vue ou de dossier ne fige plus l’appli.

## 0.23.0 · Un son plus propre

- **Fondus anti-clic** au début, à la pause et à l’arrêt des sons.
- Limiteur plus doux : ta voix n’est plus déformée par un son fort.

## 0.22.0 · Son stable et navigation instantanée

- Plus de coupures qui reviennent au fil des minutes.
- Reprise automatique après une veille ou un micro débranché.
- Les pages s’ouvrent tout de suite.

## 0.21.0 · Lecture, Pause et Stop sur le pad

- Trois grands boutons en bas du pad.
- Une erreur ne ferme plus l’appli en plein direct, et une seule fenêtre s’ouvre à la fois.

## 0.20.6 · Accueil du pad en deux colonnes

- Favoris à gauche, récents à droite.
- Deux écoutes : « d’ici » ou « la sélection ».

## 0.20.5 · Copier la sélection ou le bloc

- Deux boutons séparés pour copier un passage ou un bloc entier.
- Images des boutons recadrées toutes seules, et éditeur du pad en pleine largeur.

## 0.20.4 · Point de lecture séparé

- Cliquer sur l’onde pose un point de lecture sans perdre la sélection.

## 0.20.3 · Copier, coller et zoom

- **Copier et coller** entre les sons, et entre l’appli et le pad.
- Zoom dans le sélecteur d’extraits.

## 0.20.2 · Tailles libres sur le pad

- Tire le coin d’un bouton pour changer sa taille.
- Ordre personnalisé, et image sur tout le bouton.

## 0.20.1 · Pad à jour en direct

- Favoris et récents suivent le PC tout de suite.
- Un même son peut avoir plusieurs boutons.

## 0.20.0 · Éditeur à blocs et glisser-déposer

- **L’éditeur travaille par blocs** : couper, déplacer, fondus à tirer à la souris.
- **Glisse des fichiers ou des dossiers** dans la bibliothèque.
- Retrouver un fichier d’origine déplacé.

## 0.19.1 · Grandes images sur le pad

- Images plus grandes, et le menu du navigateur ne s’ouvre plus au clic droit.

## 0.19.0 · Mini-menu et volumes du pad

- Menu ▾ sur chaque bouton : boucle, pause, volume, favori.
- Les boutons montrent la lecture en cours et le temps restant.
- **Volume de ta voix** et des applis, dans l’appli et sur le pad.

## 0.18.2 · Un son à partir d’un extrait

- Enregistre seulement le passage choisi, ou transforme un extrait en nouveau son.

## 0.18.1 · Correction du clic droit

- Le clic droit sur un son ne ferme plus l’appli.
- Plusieurs extraits par son aussi sur le pad.

## 0.18.0 · Plusieurs extraits et baisse automatique

- **Plusieurs extraits par son**, chacun avec sa boucle et son raccourci.
- **La musique baisse quand tu parles**, ou pendant un son.
- Choisir plusieurs sons à la fois.

## 0.17.5 · Clic droit et boucles

- Clic droit sur un son pour ses options ; le même raccourci lance et arrête une boucle.

## 0.17.4 · Plus de micros compatibles

- Le moteur accepte beaucoup plus de micros et de formats, et revient en arrière si l’installation échoue.

## 0.17.3 · Décor Sakura nettoyé

- Panneaux de l’interface illustrée redessinés.

## 0.17.2 · Grille avec icônes

- Liste ou grille dans l’interface Originale, avec une icône par son.

## 0.17.1 · Gérer ses sons depuis le pad

- Renommer, déplacer, créer un extrait ou un raccourci depuis le téléphone.

## 0.17.0 · Le pad sur téléphone

- **Ton téléphone devient une télécommande** : scanne le QR code, compose tes pages et tes boutons.
- **Studio sur le téléphone** pour enregistrer et couper des sons.

<a id="debuts"></a>

# MicroLive : les débuts (0.1 à 0.14)

## 0.14.0 · Interface illustrée

- Nouvelle interface dessinée, avec cerisiers et lanternes (la future Sakura).
- Une icône personnelle pour chaque son.

## 0.10.0 · Styles et icônes

- Essais de dispositions, de styles et d’icônes personnelles.

## 0.9.3 · Deux micros

- Mélange deux micros et choisis où part le son.

## 0.9.1 · Derniers instants plus solides

- La mémoire continue même si une source se coupe un moment.

## 0.9.0 · Extraits et corbeille

- **Choisis un passage sur l’onde** et joue-le, en boucle ou avec son raccourci.
- Retirer un son, ou supprimer aussi ses fichiers.
- Un dossier pour tous les enregistrements.

## 0.8 · Ordre des dossiers et fondus

- Range tes dossiers dans l’ordre que tu veux.
- Fondus d’entrée et de sortie, et coupes adoucies.

## 0.7 · Couper des passages

- Supprime un passage d’un son, et annule si besoin.
- Accueil au choix, et tri par favoris.

## 0.6 · Derniers instants

- **Sauve ce qui vient de se passer**, de 10 secondes à 10 minutes.
- Diffuse tout le son du PC d’un coup.

## 0.5 · Enregistrement, éditeur et raccourcis

- **Enregistrer** le PC, une appli ou le micro.
- Premier éditeur avec l’onde du son.
- Un raccourci par son, même fenêtre réduite.

## 0.4 · Le soundboard

- **Importe tes sons**, range-les en dossiers et joue-les dans ton micro.
- Favoris, recherche, boucle et volume par son.

## 0.3.2 · Un moteur audio maison

- **Moteur audio de l’appli**, installé dans ton vrai micro, sans câble virtuel ni redémarrage.
- L’installation se vérifie toute seule et revient en arrière en cas d’échec.

## 0.1 · Le tout premier prototype

- Envoie le son d’une ou plusieurs applis choisies dans le micro, avec ta voix.

*Je n'ai pas retrouvé les notes des versions 0.2, 0.3.0, 0.3.1, 0.9.2, 0.11 à 0.13, 0.15 et 0.16.*
