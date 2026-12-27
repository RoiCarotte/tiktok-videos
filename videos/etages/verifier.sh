#!/bin/bash
# ./verifier.sh <vidéo> <épisode> : durée, niveau, retranscription de chaque réplique, planche de 20 images
cd "$(dirname "$0")"; ffprobe -v error -show_entries format=duration,size -of compact $1; ffmpeg -hide_banner -i $1 -af volumedetect -vn -f null - 2>&1 | grep -E "(mean|max)_vol" | cut -d: -f2
ffmpeg -v error -y -i $1 -ac 1 -ar 16000 mix.wav; python3 ecoute.py mix.wav $2 2>/dev/null
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $1); rm -f v_*.jpg; for i in $(seq 0 19); do ffmpeg -v error -y -ss $(python3 -c "print(.4+$i*($D-.9)/19)") -i $1 -frames:v 1 -vf scale=230:-1 v_$(printf %02d $i).jpg; done; montage v_*.jpg -tile 10x2 -geometry +3+3 pl.jpg
