"""Assemble les prises retenues : voix.pkl (44,1 kHz) et temps.json (début, fin et mots de chaque réplique)."""
import json, pickle, numpy as np, soundfile as sf
from scipy.signal import resample_poly
SR=44100; D=json.load(open('dialogue.json')); S=json.load(open('prises.json')); t=.12; T=[]; P=[]
for i,d in enumerate(D):
    x,sr=sf.read(S[d['id']][1],dtype='float32'); assert sr==24000; x=resample_poly(x,147,80).astype(np.float32); n=len(x)/SR
    if d['id']=='d8': t=T[-1]['debut']+.05                # les deux Lina répondent en même temps
    g=[]
    for m in d['affiche'].split():                        # la ponctuation seule reste collée au mot d'avant
        if m in '?!:': g[-1]+=' '+m
        else: g.append(m)
    p=np.array([len(m)+1.5+(3 if m[-1] in '?!.,…:' else 0) for m in g]); k=np.concatenate([[0],np.cumsum(p)])/p.sum()*n+t
    T.append(dict(id=d['id'],qui=d['qui'],debut=round(t,3),fin=round(t+n,3),mots=[[m,round(float(k[j]),3),round(float(k[j+1]),3)] for j,m in enumerate(g)])); P.append(x)
    t=max(t+n,T[-2]['fin'] if len(T)>1 else 0)+d['silence']
json.dump(dict(lignes=T,duree=round(t,2)),open('temps.json','w'),ensure_ascii=False); pickle.dump(P,open('voix.pkl','wb')); print('durée',round(t,1))
assert 60<t<120, 'entre 1 et 2 minutes'
