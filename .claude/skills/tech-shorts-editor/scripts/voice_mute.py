#!/usr/bin/env python3
"""python3 mute.py DIR t0 t1   silences a small rest of a word in voice.wav (finished time, 12 ms fades), the picture stays as it is; the old file is kept as voice_before.wav"""
import sys, wave, shutil, os, numpy as np
d,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); f=d+'/voice.wav'
if not os.path.exists(d+'/voice_before.wav'): shutil.copy(f,d+'/voice_before.wav')
r=wave.open(f); p=r.getparams(); x=np.frombuffer(r.readframes(r.getnframes()),np.int16).astype(np.float32).copy(); r.close(); i,j=int(a*p.framerate),int(b*p.framerate); n=int(.012*p.framerate); g=np.ones(len(x),np.float32); g[i:j]=0; g[i-n:i]=np.linspace(1,0,n); g[j:j+n]=np.linspace(0,1,n); x*=g
w=wave.open(f,'wb'); w.setparams(p); w.writeframes(x.round().astype(np.int16).tobytes()); w.close(); print(d.split('/')[-1],'silent',a,'-',b,'length',round(len(x)/p.framerate,2))
