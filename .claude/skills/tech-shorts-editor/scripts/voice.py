# voice.py OUT.wav CHAIN(A|B) s e s e .. : cuts the kept parts out of vo.wav (short fades, natural pauses) and polishes them: declip, EQ, de-esser (only sharp moments), even loudness, -14 LUFS
import sys,subprocess,re,numpy as np
SR=48000; ff=lambda a,**k: subprocess.run(['ffmpeg','-y','-v','info','-nostats']+a,capture_output=True,**k)
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','vo.wav','-f','f32le','-'],capture_output=True).stdout,np.float32); out,ch=sys.argv[1:3]; v=list(map(float,sys.argv[3:])); o=[]
for s,e in zip(v[::2],v[1::2]):
    y=x[round(s*SR):round(e*SR)].copy(); n=int(.012*SR); m=int(.05*SR); y[:n]*=np.linspace(0,1,n); y[-m:]*=np.linspace(1,0,m)**1.5; o.append(y)
y=np.concatenate(o); raw=['-f','f32le','-ar',str(SR),'-ac','1','-i','-']; t=out[:-4]+'_cut.wav'; ff(raw+['-c:a','pcm_f32le',t],input=y.tobytes())
EQ={'A':'highpass=f=75,equalizer=f=330:t=q:w=0.9:g=-3.5,equalizer=f=1700:t=q:w=1.0:g=2,equalizer=f=4200:t=q:w=1.2:g=3.5','B':'highpass=f=65,equalizer=f=120:t=q:w=0.8:g=2,equalizer=f=360:t=q:w=1.0:g=-3,equalizer=f=1700:t=q:w=1.0:g=1.5,equalizer=f=4200:t=q:w=1.2:g=2,equalizer=f=9500:t=q:w=0.8:g=-2'}[ch]
y=np.frombuffer(ff(['-i',t,'-af','adeclip,'+EQ,'-f','f32le','-']).stdout,np.float32)
# de-esser: 5-12 kHz is turned down only where it is loud compared with the rest of the voice
N,H=1024,256; w=np.hanning(N+1)[:-1]; p=np.concatenate([np.zeros(N,np.float32),y,np.zeros(N+H,np.float32)]); k=(len(p)-N)//H+1; F=np.fft.rfft(np.lib.stride_tricks.sliding_window_view(p,N)[::H][:k]*w,axis=1); f=np.fft.rfftfreq(N,1/SR); P=np.abs(F)**2
hi=P[:,(f>5000)&(f<12000)].sum(1); ref=np.median(P[:,(f>120)&(f<4000)].sum(1)[P.sum(1)>np.percentile(P.sum(1),45)]); over=10*np.log10(hi/ref+1e-9)-(-19.5); g=-np.clip(over*.8,0,13); g=np.convolve(np.minimum(g,np.minimum(np.roll(g,1),np.roll(g,-1))),np.ones(3)/3,'same')
sh=np.clip((f-3800)/1400,0,1)*np.clip((15000-f)/3000,0.3,1); F*=10**(g[:,None]*sh[None]/20); r=np.fft.irfft(F,axis=1)*w; q=np.zeros(len(p)); c=np.zeros(len(p))
for i in range(k): q[i*H:i*H+N]+=r[i]; c[i*H:i*H+N]+=w*w
y=(q/np.maximum(c,1e-3))[N:N+len(y)].astype(np.float32); print('de-esser: %.0f %% of the time, most %.1f dB'%(100*(g<-.5).mean(),g.min()))
CP='acompressor=threshold=-24dB:ratio=2:attack=12:release=140:knee=6,acompressor=threshold=-15dB:ratio=2.5:attack=4:release=80:knee=4'; I=lambda e: float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e.decode())[-1])
g=-14-I(ff(raw+['-af',CP+',ebur128=peak=true','-f','null','-'],input=y.tobytes()).stderr)
for _ in range(3): A=CP+f',volume={g:.2f}dB,alimiter=limit=0.80:attack=3:release=60:level=disabled:latency=1'; z=ff(raw+['-af',A+',ebur128=peak=true','-f','null','-'],input=y.tobytes()).stderr; L=I(z); g+=-14-L
ff(raw+['-af',A,'-ar','48000','-ac','1','-c:a','pcm_s24le',out],input=y.tobytes()); z=z.decode(); print(out,f'{len(y)/SR:.1f} s',L,'LUFS LRA',re.findall(r'LRA:\s+([\d.]+) LU',z)[-1],'peak',re.findall(r'Peak:\s+(-?[\d.]+)',z)[-1])
