"""Répliques de l'épisode avec les voix choisies (Lina = voix/lina.wav, Milo = voix/milo.wav, voix de synthèse inventées). Jusqu'à 4 prises par réplique, Whisper garde la plus claire (prises.json)."""
import json, re, difflib, unicodedata
import numpy as np, torch, sherpa_onnx as s, soundfile as sf
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(2)
REF="Pourquoi il s'arrête ? Appuie, vite ! Non… l'écoute pas ! C'est pas moi !"
D=json.load(open('dialogue.json'))
# https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2
W='/home/claude/voix/sherpa-onnx-whisper-small/small'
a=s.OfflineRecognizer.from_whisper(encoder=W+'-encoder.int8.onnx',decoder=W+'-decoder.int8.onnx',tokens=W+'-tokens.txt',language='fr',task='transcribe')
def net(x): return re.sub('[^a-z0-9]','',unicodedata.normalize('NFD',x.lower().replace('13','treize')).encode('ascii','ignore').decode())
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base",device_map="cpu",dtype=torch.bfloat16)
V={q:m.create_voice_clone_prompt(ref_audio=f'voix/{f}.wav',ref_text=REF) for q,f in(('L','lina'),('M','milo'))}; V['C']=V['L']
score={}
for d in D:
    for g in range(4):
        k=f"voix/{d['id']}_{g}.wav"
        torch.manual_seed(20+g); w,sr=m.generate_voice_clone(text=d['dit'],language='French',voice_clone_prompt=V[d['qui']],max_new_tokens=90)
        x=np.asarray(w[0],np.float32); f=np.where(np.abs(x)>.015)[0]
        if not len(f): continue
        x=x[max(0,f[0]-700):f[-1]+1900]; y=np.concatenate([np.zeros(8000,'f4'),x,np.zeros(8000,'f4')]); st=a.create_stream(); st.accept_waveform(sr,y); a.decode_stream(st)
        n=difflib.SequenceMatcher(None,net(d['dit']),net(st.result.text)).ratio(); print(d['id'],d['qui'],g,round(n,2),round(len(x)/sr,2),st.result.text,flush=True)
        sf.write(k,x,sr)
        if d['id'] not in score or n>score[d['id']][0]+.02: score[d['id']]=(n,k)
        if n>.93: break
    json.dump(score,open('prises.json','w'))
print('FINI',flush=True)
