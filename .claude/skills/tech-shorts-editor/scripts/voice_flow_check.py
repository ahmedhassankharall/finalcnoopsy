#!/usr/bin/env python3
"""Places where he goes on speaking right behind the end of a kept piece, or was speaking right before its start: there a syllable can be missing or a rest of another word can stay.
python3 flow_check.py DIR ..   output time, side, raw time, distance to the next sound (s). Everything listed is checked with rawex.py (words of the raw recording around the cut)"""
import sys, json, subprocess, numpy as np
for d in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',d+'/raw.mp4','-vn','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768; h=160; n=len(x)//h; e=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-6); e=np.convolve(e,np.ones(3)/3,'same'); q=[(round(a*30)/30,round(b*30)/30) for a,b in json.load(open(d+'/segs.json'))]; sp=np.percentile(np.concatenate([e[int(a*100):int(b*100)] for a,b in q]),75); on=e>sp-15; o=[]; t=0
    for i,(a,b) in enumerate(q):
        A,B=int(round(a*100)),int(round(b*100)); nx=q[i+1][0] if i+1<len(q) else 1e9; pv=q[i-1][1] if i else -1
        r=np.where(on[B:B+13])[0]; l=np.where(on[max(0,A-13):A][::-1])[0]
        if len(r) and nx-b>.12 and on[B:B+22].mean()>.45: o.append(f'{t+b-a:.2f}s END raw {b:.2f} +{r[0]/100:.2f}')
        if len(l) and i and a-pv>.12 and on[max(0,A-22):A].mean()>.45: o.append(f'{t:.2f}s START raw {a:.2f} -{l[0]/100:.2f}')
        t+=b-a
    print(d.rstrip('/').split('/')[-1],'|',' ; '.join(o) or 'nothing',flush=True)
