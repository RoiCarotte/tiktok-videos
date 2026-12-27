import sys,json,soundfile as sf,numpy as np,sherpa_onnx as s
W='/home/claude/voix/sherpa-onnx-whisper-small/small'
a=s.OfflineRecognizer.from_whisper(encoder=W+'-encoder.int8.onnx',decoder=W+'-decoder.int8.onnx',tokens=W+'-tokens.txt',language='fr',task='transcribe')
x,sr=sf.read(sys.argv[1],dtype='float32'); x=x if x.ndim==1 else x[:,0]
for l in json.load(open('ep/'+sys.argv[2]+'/temps.json'))['lignes']:
    if 1:
        y=x[int((l['debut']-.1)*sr):int((l['fin']+.15)*sr)]; st=a.create_stream(); st.accept_waveform(sr,np.concatenate([np.zeros(sr//2,'f4'),y,np.zeros(sr//2,'f4')])); a.decode_stream(st); print(l['id'],l['debut'],st.result.text)
