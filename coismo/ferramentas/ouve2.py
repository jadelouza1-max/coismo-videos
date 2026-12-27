import sys,json,subprocess,difflib,re,numpy as np;from faster_whisper import WhisperModel
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','audio/vo.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
T=json.load(open('timings.json'))['times'];k=0;m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
for i,b in enumerate(json.load(open('plan.json'))['beats']):
    n=len(b['text'].split());s,e=T[k][0],T[k+n-1][1];k+=n
    t=' '.join(x.text.strip() for x in m.transcribe(np.pad(a[int(max(0,s-.08)*16000):int((e+.1)*16000)],(4800,4800)),language='pt',beam_size=5)[0]);print(f'{i+1:02} {s:.2f}-{e:.2f} {t}')
