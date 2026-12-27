import sys, json, time, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(2)
t=time.time(); m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.bfloat16); print('chargé',round(time.time()-t),flush=True)
for nom,texte,ton in json.load(open(sys.argv[1])):
    t=time.time(); torch.manual_seed(7)
    w,sr=m.generate_voice_design(text=texte,language="French",instruct=ton,max_new_tokens=160)
    sf.write(f'qw_{nom}.wav',w[0],sr); print(nom,'durée',round(len(w[0])/sr,1),'calcul',round(time.time()-t),flush=True)
