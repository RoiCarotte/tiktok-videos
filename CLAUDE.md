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

## Essai « Les étages interdits » (27/12/2026)
Demandé par le propriétaire, en plus des 10 vidéos. Ne pas faire d'autre épisode ni programmer celui-ci sans son accord écrit.
Un ascenseur s'arrête à des étages qui n'existent pas ; chaque étage est un monde avec son piège. Milo (on voit par ses yeux), Lina, les Copies (doubles aux yeux qui brillent). Univers original.
Sources dans `videos/etages/` : `voix_ep1.py` (voix), `scene.html` + `filme.mjs` (3D three.js, `node filme.mjs stills 1,5` puis `video`), `son.py` (mixage).

## Bilan du dimanche
Chiffre le plus important : temps moyen regardé divisé par la durée. Objectif : passer d'environ 20 % à 50 %. Comparer l'ancien et le nouveau format, avec et sans voix.
Lire dans Buffer (`list_posts`, `includeMetrics: true`) toutes les statistiques fournies : vues, likes, commentaires, partages. Comparer à âge égal (une vidéo de la veille n'a pas eu le temps de monter). Noter le résultat dans `journal.json`. Avec moins de 8 vidéos, parler d'indice, pas de conclusion. Environ 2 vidéos sur 3 reprennent le style gagnant, 1 sur 3 essaie autre chose.
