# Vidéos TikTok de RoiCarotte

Vidéos animées 1080x1920, 10 à 15 s, en français, fabriquées en Python (cairo + ffmpeg).
Tout ce dépôt est public : aucune donnée personnelle, aucun mot de passe.

## Règles fixes
- 10 vidéos par semaine, TikTok uniquement, sans rien payer : une chaque jour à 18h00, plus une deuxième à 12h00 le lundi, le mercredi et le vendredi (Europe/Paris). Avant de fabriquer, regarder dans `journal.json` les créneaux déjà pris et ne remplir que les créneaux vides.
- Publication par **Buffer** (gratuit : 10 posts en attente à la fois). Metricool n'est plus utilisé.
- Le propriétaire regarde et valide les vidéos dans la conversation Claude, en une fois pour la semaine. Sans son accord écrit sur une vidéo, rien n'est programmé ni publié. Une vidéo validée est programmée dans Buffer (`customScheduled`, `saveToDraft: false`).
- Mention IA activée (`metadata.tiktok.isAiGenerated: true`).
- **Nouveau format depuis le 27/12/2026** (les premières vidéos étaient quittées après 3 à 5 s sur 21 à 25 s) :
  - Pas d'intro ni de carte de titre : l'image la plus surprenante, déjà en mouvement, dès la première image, avec l'accroche en quelques mots par-dessus.
  - 10 à 15 s, une seule idée par vidéo. La réponse arrive vers la fin, et la dernière image s'enchaîne avec la première (boucle).
  - Quelque chose de nouveau à l'écran toutes les 1 à 2 s. Pas d'écran de fin « dis-le en commentaire » : la question va dans la description.
  - Deux thèmes seulement : illusions et défis visuels ; faits surprenants montrés en image. Quiz vrai/faux en pause. Jamais deux fois la même idée.
  - Sur 2 ou 3 vidéos de la semaine, tester une voix (`voix.py`) qui dit juste le fait. Pas de personnages ni d'histoire racontée.
  - Les vidéos déjà programmées avant cette date restent comme elles sont.
- Chaque fait est vérifié sur au moins deux sources fiables avant d'être écrit. Pas de conseil médical, pas de personne réelle vivante, pas de personnage ou musique protégés.
- Ne jamais refaire un fait déjà listé dans `journal.json`.

## Fabriquer une vidéo
1. Lire `journal.json` : thème suivant, style à reprendre (`style_gagnant`), faits déjà utilisés.
2. Créer `videos/<nom>.py` avec `from moteur import *` : des scènes `f(c, t)` puis `lancer(...)`. Modèles : `animaux.py` (3 faits), `quiz_corps.py` (quiz), `histoire.py` (frise, fond clair), `illusions.py` (test), `feuille.py` (une histoire qui monte), `carte.py` (cartes à la vraie échelle, `pays.json`), `baies.py` (jeu rapide), `intrus_noel.py` (trouve l'intrus). La première image sert de couverture : l'accroche doit y être lisible.
3. `pip install --break-system-packages cairocffi opencv-python-headless`, puis `python3 <nom>.py stills`, regarder `stills.jpg` : rien ne dépasse, rien ne se chevauche. Zone sûre : y entre 220 et 1520, x entre 90 et 960.
4. `python3 <nom>.py render`, vérifier taille, durée et présence du son avec ffprobe.
5. Ajouter le mp4, le script et l'entrée du journal ; commit et push sur `main`.
6. Lien à donner à Buffer (`upload_asset`) : `https://raw.githubusercontent.com/RoiCarotte/tiktok-videos/main/videos/<nom>.mp4`.

## Histoires racontées (voix off et personnages)
**Format abandonné : le propriétaire l'a vu le 22/12/2026 et n'en veut pas. Ne plus en faire, sauf s'il le redemande.** Notes gardées pour mémoire :
- Modèle : `videos/place_vide.py` (scènes calées sur la voix), `persos.py` (personnages et décors originaux), `voix.py` (voix française locale ; `sid=5`). `pip install --break-system-packages sherpa-onnx soundfile`.
- Une histoire différente à chaque fois. Si elle est longue : plusieurs parties, un jour chacune (partie 1, le lendemain partie 2...), 4 au maximum, avec « PARTIE n » affiché et une fin qui donne envie de voir la suite.
- Personnages, textes et nom à nous : ne jamais reprendre ceux d'une autre chaîne. Ne pas présenter une histoire inventée comme vraie.
- Contrôler la voix en la retranscrivant avec Whisper (sherpa-onnx, modèle small) : Claude n'entend pas le son.

## Série « Milo & Lina » (première histoire : « Les étages interdits » ; demandée par le propriétaire le 27/12/2026)
**État : épisode 1 validé et programmé le 27/12/2026. Cette série remplace les vidéos courtes et le calendrier des « Règles fixes » (la règle « pas de personnages ni d'histoire racontée » ne s'applique plus).** Toujours 10 vidéos par semaine, à 18h00 les jours à une vidéo, à 12h00 et 18h00 les jours à deux. Quand une histoire est finie, en inventer une nouvelle.

| Jour | Vidéos |
|---|---|
| Lundi | histoire A, se termine sur un choix |
| Mardi | 2 vidéos : A avec le choix 1 et sa fin ; A avec le choix 2 et sa fin |
| Mercredi | nouvelle histoire complète, sans choix |
| Jeudi | histoire B, se termine sur un choix |
| Vendredi | 2 vidéos : les deux fins de B |
| Samedi | histoire C, se termine sur un choix |
| Dimanche | 2 vidéos : les deux fins de C |

- **Fabrication le samedi à partir de 16h36** (tâche programmée) : la limite d'utilisation du propriétaire se remet à zéro le samedi à 15h. On fabrique alors la semaine du lundi suivant. Buffer gratuit = 10 posts en attente : programmer le reste le dimanche après 18h30.
- **Règles du samedi (demande du propriétaire, 27/12/2026 à 22h02 ; elles remplacent « au fur et à mesure » dans le texte de la tâche) :** Claude trouve toutes les idées d'histoires lui-même, sans rien lui demander. Il envoie les 10 vidéos d'un seul coup, quand elles sont toutes finies, numérotées de 1 à 10 avec jour, heure et titre, puis pose une seule question de validation. Il répond en un message (tout, ou tout sauf certains numéros). But : consommer le moins possible, donc peu de messages et pas d'aperçus intermédiaires.
- **Varier les genres (demande du propriétaire, 27/12/2026 à 23h44 : « là tu fais surtout de l'horreur ») :** les 4 histoires d'une semaine sont de 4 genres différents, une seule au plus fait peur. Piocher dans : comédie, aventure, enquête, science-fiction, fantastique joyeux, défi ou compétition, histoire touchante, voyage dans le temps, catastrophe drôle. Changer aussi l'ambiance : lieux de jour, couleurs claires, musique joyeuse, fins heureuses ou drôles, pas toujours une fin qui inquiète. Noter le genre dans `journal.json` et ne pas refaire les mêmes 4 genres deux semaines de suite. `#horreur` seulement sur l'histoire qui fait peur.
- **Varier les durées entre 1 min et 2 min (même demande) :** sur 10 vidéos, environ 4 de 1 min à 1 min 15, 4 de 1 min 20 à 1 min 40 et 2 de 1 min 45 à 2 min. Repère : 27 répliques font environ 1 min 05, 50 répliques environ 2 min. Au bilan, comparer les genres et les durées.
- Épisodes de 1 à 2 minutes. Il regarde et valide toujours chaque vidéo avant programmation, en une fois pour la semaine.
- **Titres et descriptions TikTok : ne jamais dire ce qui se passe dans la vidéo** (demande du propriétaire, 27/12/2026). Donner « Milo & Lina », le numéro, une phrase qui intrigue, « A ou B ? » s'il y a un choix, et les hashtags. Pas de personnage double, de monstre, de lieu ni de fin révélés. Même règle pour le texte affiché au début de la vidéo.
- Compte TikTok renommé le 27/12/2026 : `milo.lina.officiel` (avant : `roi_carotte`). Photo de profil : `profil/profil-milo-lina.png`. Milo est roux, sweat orange (`lina(GARCON)` dans `scene.html`).
- **Chaque nouvelle histoire est vraiment nouvelle : autre lieu, autre aventure, autre idée de départ (demande du propriétaire, 27/12/2026).** L'ascenseur ne sert que pour l'histoire de l'épisode 1 et ses deux fins. Ce qui reste toujours pareil : Milo, Lina, leurs voix, le style de dessin.
- Personnages : Milo (on voit par ses yeux), Lina, les Copies (doubles aux yeux qui brillent). Univers original, rien d'une autre chaîne.
- Voix fixes : Lina = `voix/lina.wav`, Milo = `voix/milo.wav` (voix inventées par synthèse, choisies par lui). Une Copie a la voix de celui qu'elle copie, avec l'écho de `son.py`.
- Nouveau personnage qui parle : pas à chaque épisode. Fille = voix de fille, garçon = voix de garçon, monstre = voix de monstre, avec la bonne intonation. L'inventer avec `inventer_voix.py` (description en français), garder le wav dans `voix/` et le réutiliser.
- Tout garder dans `videos/etages/` pour aller plus vite : décors, personnages, voix, répliques, scripts.

Fabriquer un épisode (dans `videos/etages/`, un dossier `ep/<nom>/` par épisode ; `npm i three@0.170` dans `videos/etages/`) :
1. `ep/<nom>/dialogue.json` : répliques (`id`, `qui`, `dit`, `affiche`, `silence` ; `net: 1` = voix sans effet). Viser 25 à 30 répliques pour dépasser la minute.
2. `python3 brouillon.py <nom>` (minutage provisoire), `ep/<nom>/plans.js` (mise en scène : décor, plans, `etat`), puis `./planche.sh <nom>` : une image par plan, à regarder.
3. `python repliques.py <nom> ...` : voix (modèle libre Qwen3-TTS, venv avec `pip install qwen-tts sherpa-onnx soundfile` ; Whisper contrôle). Environ 20 s par réplique. Rien d'autre de lourd en même temps : la machine n'a que 8 Go. Nouvelle voix : `inventer_voix.py`, puis une ligne dans `PERSOS`.
4. `python3 minutage.py <nom>`, `ep/<nom>/sons.json` (bruitages), `python3 son.py <nom>`.
5. `./rendre.sh <nom> <sortie.mp4>` (6 à 10 min), puis `python3 ecoute.py mix.wav <nom>` pour vérifier que chaque réplique s'entend.
Outils partagés : `scene.html` (moteur, personnages, cabine et couloir de l'épisode 1), `ep/2` (aquarium, œil géant), `ep/3/decor.js` (chambre de géant, ours, train), `ep/3b` (chat géant), `ep/4/decor.js` (route à minuit, cabine téléphonique, bus, visage de Milo), `ep/4a` (intérieur de bus, montre), `ep/4b` (téléphone portable), `ep/5` (cuisine de jour, jardin et piscine, pâte à crêpes vivante : voix `voix/pate.wav`, lettre `B` ; `gros: 1` = voix géante ; musique rigolote `pizz` dans `sons.json`).
Pour aller vite : écrire tous les dialogues, dessiner et regarder toutes les planches d'abord, puis `./chaine.sh <ep>=<sortie.mp4> ...` enchaîne voix, son et rendu (environ 20 min par épisode ; 2 h au maximum par lancement en arrière-plan). Ensuite `./verifier.sh <vidéo> <ep>`, `publier.py`, puis `etat.py` après accord. Relire `voix.log` : une réplique notée sous 0,8 est mal prononcée, la reformuler.

## Bilan du samedi
Chiffre le plus important : temps moyen regardé divisé par la durée. Objectif : passer d'environ 20 % à 50 %. Comparer l'ancien et le nouveau format, avec et sans voix.
Lire dans Buffer (`list_posts`, `includeMetrics: true`) toutes les statistiques fournies : vues, likes, commentaires, partages. Comparer à âge égal (une vidéo de la veille n'a pas eu le temps de monter). Noter le résultat dans `journal.json`. Avec moins de 8 vidéos, parler d'indice, pas de conclusion. Environ 2 vidéos sur 3 reprennent le style gagnant, 1 sur 3 essaie autre chose.
