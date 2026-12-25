# soft_end.py DIR : Honor Power 3: soft end of the word at raw 88.17 s in voice.wav (user approved this voice)
import wave,json,sys,numpy as np
d=sys.argv[1]; f=d+'/voice.wav'; r=wave.open(f); p=r.getparams(); x=np.frombuffer(r.readframes(r.getnframes()),np.int16).astype(np.float32).copy(); r.close(); t=0
for a,b in json.load(open(d+'/segs.json')):
    a,b=round(a*30)/30,round(b*30)/30; t+=b-a
    if abs(b-88.1667)<.01: break
else: sys.exit('place not found')
j=int(round(t*p.framerate)); n=int(.055*p.framerate); x[j-n:j]*=np.linspace(1,0,n)**1.2; w=wave.open(f,'wb'); w.setparams(p); w.writeframes(x.round().astype(np.int16).tobytes()); w.close(); print('soft ending at',round(t,2))
