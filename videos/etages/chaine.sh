#!/bin/bash
# ./chaine.sh <épisode>=<sortie> ... : voix, minutage, son, rendu, l'un après l'autre
cd "$(dirname "$0")"
for x in "$@"; do e=${x%%=*}; o=${x#*=}; echo "=== $e $(date +%H:%M)"
MALLOC_ARENA_MAX=2 ../casting/q/bin/python repliques.py $e > ep/$e/voix.log 2>&1 && python3 minutage.py $e && python3 son.py $e && ./rendre.sh $e $o || echo "ECHEC $e"
echo "--- $e $(date +%H:%M)"; done; echo CHAINE FINIE
