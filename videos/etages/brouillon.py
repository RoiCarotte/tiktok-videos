"""python3 brouillon.py <épisode> : minutage provisoire, pour dessiner avant que les voix soient prêtes."""
import json, sys
p=f'ep/{sys.argv[1]}/'; t=.12; T=[]
for d in json.load(open(p+'dialogue.json')):
    x=.3+.05*len(d['dit']); w=[]
    for m in d['affiche'].split():
        if m in '?!:': w[-1]+=' '+m
        else: w.append(m)
    T.append(dict(id=d['id'],qui=d['qui'],debut=t,fin=t+x,mots=[[m,t+i*x/len(w),t+(i+1)*x/len(w)] for i,m in enumerate(w)])); t+=x+d['silence']
json.dump(dict(lignes=T,duree=t),open(p+'temps.json','w')); print(sys.argv[1],round(t,1))
