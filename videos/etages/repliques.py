"""Répliques de l'épisode avec les voix choisies (Lina = voix/lina.wav, Milo = voix/milo.wav, voix de synthèse inventées). Jusqu'à 4 prises par réplique, Whisper garde la plus claire (prises.json)."""
import json, os, time, sys, re, difflib, unicodedata
import numpy as np, torch, sherpa_onnx as s, soundfile as sf
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(2)
REF="Pourquoi il s'arrête ? Appuie, vite ! Non… l'écoute pas ! C'est pas moi !"
W='/home/claude/voix/sherpa-onnx-whisper-small/small'
a=s.OfflineRecognizer.from_whisper(encoder=W+'-encoder.int8.onnx',decoder=W+'-decoder.int8.onnx',tokens=W+'-tokens.txt',language='fr',task='transcribe')
def net(x):
    x=re.sub(r'\b10\b','dix',re.sub(r'\b3\b','trois',re.sub(r'\b2\b','deux',re.sub(r'\b1\b','un',x))))
    return re.sub('[^a-z0-9]','',unicodedata.normalize('NFD',x.lower().replace('13','treize').replace('12','douze').replace('14','quatorze').replace('11','onze')).encode('ascii','ignore').decode())
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base",device_map="cpu",dtype=torch.bfloat16)
# un personnage = une lettre, un wav dans voix/, et le texte exact dit dans ce wav
PERSOS=dict(L=('lina',REF),M=('milo',REF),G=('gardien',"Qui a réveillé l'étage moins sept ? Une énigme. Une seule. Si vous vous trompez, je garde l'ascenseur."),
    N=('ours',"Oh ! Des nouveaux jouets ! N'ayez pas peur. Je prends toujours soin de mes jouets. Un… Deux… Trois…"),P=('nina',"Moi, c'est Nina. Je suis là depuis trois ans. Personne n'a jamais osé tirer dessus."))
PERSOS['B']=('pate',"Ha ha ha ha ! Papa ! Moi, j'ai faim ! Encore ! Encore des gâteaux ! Ha ha ha !")
PERSOS['T']=PERSOS['M']   # Milo au téléphone
V={q:m.create_voice_clone_prompt(ref_audio=f'voix/{f}.wav',ref_text=x) for q,(f,x) in PERSOS.items() if os.path.exists(f'voix/{f}.wav')}; V['C']=V['L']
faits=0
for n in sys.argv[1:]:                                  # python repliques.py 1a 1b ...
    E=f'ep/{n}'; D=json.load(open(E+'/dialogue.json')); score=json.load(open(E+'/prises.json')) if os.path.exists(E+'/prises.json') else {}
    for d in D:
        if d['id'] in score: continue
        for g in range(3):
            k=f"{E}/{d['id']}_{g}.wav"; t0=time.time()
            torch.manual_seed(20+g); w,sr=m.generate_voice_clone(text=d['dit'],language='French',voice_clone_prompt=V[d['qui']],max_new_tokens=130)
            x=np.asarray(w[0],np.float32); f=np.where(np.abs(x)>.015)[0]
            if not len(f): continue
            x=x[max(0,f[0]-700):f[-1]+1900]; y=np.concatenate([np.zeros(8000,'f4'),x,np.zeros(8000,'f4')]); st=a.create_stream(); st.accept_waveform(sr,y); a.decode_stream(st)
            n=difflib.SequenceMatcher(None,net(d['dit']),net(st.result.text)).ratio(); print(d['id'],d['qui'],g,round(n,2),round(len(x)/sr,2),st.result.text,f'[{time.time()-t0:.0f}s]',flush=True)
            sf.write(k,x,sr)
            if d['id'] not in score or n>score[d['id']][0]+.02: score[d['id']]=(n,k)
            if n>.93: break
        json.dump(score,open(E+'/prises.json','w')); faits+=1
        if faits==5 or time.time()-t0>45 and faits>1: sys.stdout.flush(); os.execv(sys.executable,[sys.executable]+sys.argv)   # la mémoire gonfle et tout ralentit : on repart à neuf, les prises faites sont gardées

    print('FINI',n,flush=True)
