"""python3 etat.py <nom> <état> : change l'état d'une vidéo dans le journal et pousse."""
import json,subprocess,sys
R='/home/claude/tiktok-videos/'; j=json.load(open(R+'journal.json')); v=[v for v in j['videos'] if v['nom']==sys.argv[1]]; assert len(v)==1; v[0]['etat']=sys.argv[2]
json.dump(j,open(R+'journal.json','w'),ensure_ascii=False,indent=2); subprocess.run(['git','commit','-qam',f'{sys.argv[1]} : {sys.argv[2]}'],cwd=R,check=True); subprocess.run('git push -q; git status -sb | head -1',shell=True,cwd=R)
