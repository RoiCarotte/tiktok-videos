#!/bin/bash
# ./planche.sh <épisode> [fraction] : une image par plan -> planche_<épisode>.jpg
export EP=$1; f=${2:-.6}; rm -f st${EP}_*.jpg
node filme.mjs stills 0 > i_$EP.txt 2>&1; grep ERR i_$EP.txt && exit 1
ts=$(python3 - "$EP" "$f" <<'P'
import json,re,sys
j=json.loads(re.search(r'\{.*\}',open(f'i_{sys.argv[1]}.txt').read()).group()); p=j['plans']+[j['duree']]; f=float(sys.argv[2]); print(','.join(f'{a+(b-a)*f:.2f}' for a,b in zip(p,p[1:])))
P
)
node filme.mjs stills $ts 2>&1 | grep -E "ERR"; montage st${EP}_*.jpg -tile 9x -geometry 225x+3+3 planche_$EP.jpg
