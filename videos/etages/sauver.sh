#!/bin/bash
# copie les sources réutilisables dans le dépôt (sans les fichiers lourds ou refaits automatiquement)
R=/home/claude/tiktok-videos/videos/etages; mkdir -p $R; cd /home/claude/etages
tar cf - --exclude=node_modules --exclude='*.jpg' --exclude='*.mp4' --exclude='*.log' --exclude='*.pkl' --exclude=son.wav --exclude=mix.wav --exclude=__pycache__ --exclude='i*.txt' --exclude='r?.png' --exclude='p?.png' --exclude=l.txt . | tar xf - -C $R
