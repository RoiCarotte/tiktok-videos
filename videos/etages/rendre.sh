#!/bin/bash
# ./rendre.sh <épisode> <sortie.mp4> : rendu en deux moitiés, son, puis version légère pour l'envoi
set -e; export EP=$1; n=$(python3 -c "import json;print(int(json.load(open('ep/$1/temps.json'))['duree']*30))"); h=$((n/2))
node filme.mjs video 0 $h ep/$1/a.mp4 > ep/$1/ra.log 2>&1 & p=$!
node filme.mjs video $h $n ep/$1/b.mp4 > ep/$1/rb.log 2>&1; wait $p
printf "file 'a.mp4'\nfile 'b.mp4'\n" > ep/$1/l.txt
ffmpeg -y -v error -f concat -i ep/$1/l.txt -i ep/$1/son.wav -map 0:v -map 1:a -c:v libx264 -crf 21 -preset veryfast -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5 -ar 44100 -c:a aac -b:a 192k -movflags +faststart ep/$1/tmp.mp4
mv ep/$1/tmp.mp4 $2; rm ep/$1/a.mp4 ep/$1/b.mp4; ffprobe -v error -show_entries format=duration,size -of compact $2; echo RENDU $1
