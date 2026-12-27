"""Dialogues de l'épisode 1 : voix, contrôle par retranscription, minutage pour l'image (temps.json)."""
import sys, json, pickle
sys.path.insert(0, '/home/claude/tiktok-videos/videos')
import numpy as np, sherpa_onnx as s
from voix import dire, mots, SR
def f0(x):
    r=[]
    for i in range(0,len(x)-4096,4096):
        w=x[i:i+4096]*np.hanning(4096)
        if np.abs(w).max()<.05: continue
        a=np.correlate(w,w,'full')[4095:]; lo,hi=SR//420,SR//70; k=lo+a[lo:hi].argmax()
        if a[k]>.4*a[0]: r.append(SR/k)
    return float(np.median(r)) if r else 0
if len(sys.argv)>1:
    for sid in range(10):
        x=dire(["Pourquoi il s'arrête ? Appuie, vite !"],sid=sid,vitesse=1.1)[0]; print(sid, round(f0(x)), round(len(x)/SR,2))
    sys.exit()
M,L=8,3
# (qui, texte dit, texte affiché, silence après)
D=[("L","Pourquoi il s'arrête ?","Pourquoi il s'arrête ?",.12),
   ("M","Étage treize et demi ? Mais ça existe pas !","Étage 13½ ? Mais ça existe pas !",.1),
   ("L","Appuie ! Vite !","Appuie ! Vite !",.25),
   ("M","Ça marche plus !","Ça marche plus !",1.5),
   ("C","Milo ! Sors de là !","Milo ! Sors de là !",.25),
   ("M","Lina ? Mais t'es à côté de moi !","Lina ? Mais t'es à côté de moi !",.15),
   ("L","L'écoute pas ! C'est pas moi !","L'écoute pas ! C'est pas moi !",.2),
   ("C","Regarde bien ses yeux.","Regarde bien ses yeux.",.55),
   ("M","Je sors, ou je referme ?","Je sors, ou je referme ?",1.9)]
P=[dire([d[1]],sid=M if d[0]=="M" else L,vitesse=1.12 if d[0]!="C" else .95)[0] for d in D]
t=.12; T=[]
for (q,dit,aff,sil),x in zip(D,P):
    d=len(x)/SR
    w=aff.split(); g=[]                       # la ponctuation seule reste collée au mot d'avant
    for m in w:
        if m in "?!": g[-1]+=" "+m
        else: g.append(m)
    p=np.array([len(m)+1.5+(3 if m[-1] in "?!.," else 0) for m in g]); k=np.concatenate([[0],np.cumsum(p)])/p.sum()*d+t
    T.append(dict(qui=q,debut=round(t,3),fin=round(t+d,3),mots=[[m,round(float(k[i]),3),round(float(k[i+1]),3)] for i,m in enumerate(g)]))
    t+=d+sil
json.dump(dict(lignes=T,duree=round(t,2)),open('temps.json','w'),ensure_ascii=False); pickle.dump(P,open('voix.pkl','wb'))
W='/home/claude/voix/sherpa-onnx-whisper-small/small'
a=s.OfflineRecognizer.from_whisper(encoder=W+'-encoder.int8.onnx',decoder=W+'-decoder.int8.onnx',tokens=W+'-tokens.txt',language='fr',task='transcribe')
for d,x,y in zip(D,P,T):
    st=a.create_stream(); st.accept_waveform(SR,np.concatenate([np.zeros(8000,np.float32),x,np.zeros(8000,np.float32)])); a.decode_stream(st); print(y['debut'],y['fin'],d[0],d[1],'=>',st.result.text)
print('durée',t)
