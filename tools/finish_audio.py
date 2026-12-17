# Trims silence, evens out loudness (same target as the earlier lines), writes mono mp3 and checks each by transcription.
import numpy as np,json,subprocess,sys,os
from faster_whisper import WhisperModel
SRC,DST,LINES=sys.argv[1],sys.argv[2],json.load(open(sys.argv[3]));ids=sys.argv[4:] or sorted(f[:-4] for f in os.listdir(SRC) if f.endswith('.mp3'))
sr=44100;m=WhisperModel("small",device="cpu",compute_type="int8")
def load(path,rate):
    return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',path,'-ac','1','-ar',str(rate),'-f','f32le','-'],capture_output=True).stdout,dtype=np.float32).copy()
for i in ids:
    a=load(f'{SRC}/{i}.mp3',sr);env=np.sqrt(np.convolve(a**2,np.ones(441)/441,mode='same'))
    thr=max(np.sqrt(np.mean(a**2))*0.06,1e-4);nz=np.where(env>thr*1.2)[0]
    if len(nz): a=a[max(0,nz[0]-int(0.05*sr)):min(len(a),nz[-1]+int(0.18*sr))]
    g=min(0.085/(np.sqrt(np.mean(a**2))+1e-9),0.97/(np.max(np.abs(a))+1e-9),3.0);a=a*g
    f=int(0.012*sr);a[:f]*=np.linspace(0,1,f);a[-f:]*=np.linspace(1,0,f)
    a.astype(np.float32).tofile('/tmp/fa.raw')
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','f32le','-ar','44100','-ac','1','-i','/tmp/fa.raw','-b:a','96k',f'{DST}/{i}.mp3'],check=True)
    t,_=m.transcribe(load(f'{DST}/{i}.mp3',16000),language="it",condition_on_previous_text=False)
    print(f"{i:16s} {len(a)/sr:4.1f}s g{g:.2f} | {' '.join(x.text.strip() for x in t)}",flush=True)
