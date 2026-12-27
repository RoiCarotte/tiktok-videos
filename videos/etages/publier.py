"""python3 publier.py <nom> <épisode> <date ISO> <thème> <format> <titre> : copie la vidéo dans le dépôt, l'ajoute au journal (à valider), pousse."""
import json,shutil,subprocess,sys
n,ep,d,th,f,t=sys.argv[1:]; R='/home/claude/tiktok-videos/'; shutil.copy(f'/home/claude/etages/{n}.mp4',R+'videos/')
j=json.load(open(R+'journal.json')); j['videos']=[v for v in j['videos'] if v['nom']!=n]
j['videos'].append(dict(nom=n,theme=th,format=f,duree_s=round(json.load(open(f'/home/claude/etages/ep/{ep}/temps.json'))['duree'],1),prevue=d,etat='à valider',faits=[],description=t,stats=None)); json.dump(j,open(R+'journal.json','w'),ensure_ascii=False,indent=2)
subprocess.run('bash /home/claude/etages/sauver.sh; git add -A; git commit -qm "Milo & Lina : %s (à valider)"; git push -q; git status -sb | head -1'%n,shell=True,cwd=R)
