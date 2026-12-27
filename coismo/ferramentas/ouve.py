import sys,subprocess,numpy as np;from faster_whisper import WhisperModel
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
print(sys.argv[1][-14:],' '.join(s.text.strip() for s in m.transcribe(a,language='pt',beam_size=5)[0]))
