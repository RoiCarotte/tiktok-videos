# Vidéos TikTok de RoiCarotte

Vidéos animées 1080x1920, 20 à 25 s, en français, fabriquées en Python (cairo + ffmpeg).
Tout ce dépôt est public : aucune donnée personnelle, aucun mot de passe.

## Règles fixes
- Une vidéo par jour à 18h00 (Europe/Paris), TikTok uniquement, sans rien payer.
- Publication par **Buffer** (gratuit : 10 posts en attente à la fois). Metricool sert seulement aux statistiques, sauf pour la première vidéo (23/12/2026). Ne jamais mettre la même vidéo dans les deux.
- Toujours en **brouillon** Buffer (`saveToDraft: true`), à la date et l'heure prévues (`customScheduled`). Le propriétaire approuve lui-même. Ne jamais publier directement.
- Mention IA activée (`metadata.tiktok.isAiGenerated: true`).
- Thèmes en rotation : espace et science, animaux et nature, corps humain et cerveau, histoire et records.
- Chaque fait est vérifié sur au moins deux sources fiables avant d'être écrit. Pas de conseil médical, pas de personne réelle vivante, pas de personnage ou musique protégés.
- Ne jamais refaire un fait déjà listé dans `journal.json`.

## Fabriquer une vidéo
1. Lire `journal.json` : thème suivant, style à reprendre (`style_gagnant`), faits déjà utilisés.
2. Copier `videos/espace.py` vers `videos/<nom>.py`. Réutiliser le moteur (texte, étoiles, halo, son) et réécrire les scènes : un visuel animé propre à chaque fait.
3. `pip install --break-system-packages cairocffi opencv-python-headless`, puis `python3 <nom>.py stills`, regarder `stills.jpg` : rien ne dépasse, rien ne se chevauche. Zone sûre : y entre 220 et 1520, x entre 90 et 960.
4. `python3 <nom>.py render`, vérifier taille, durée et présence du son avec ffprobe.
5. Ajouter le mp4, le script et l'entrée du journal ; commit et push sur `main`.
6. Lien à donner à Buffer (`upload_asset`) : `https://raw.githubusercontent.com/RoiCarotte/tiktok-videos/main/videos/<nom>.mp4`.

## Bilan du dimanche
Lire dans Metricool vues, likes, commentaires, partages, temps moyen regardé et taux de vidéo vue en entier. Comparer à âge égal (une vidéo de la veille n'a pas eu le temps de monter). Noter le résultat dans `journal.json`. Avec moins de 8 vidéos, parler d'indice, pas de conclusion. Environ 2 vidéos sur 3 reprennent le style gagnant, 1 sur 3 essaie autre chose.
