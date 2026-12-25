#!/usr/bin/env python3
"""python3 silence.py FILE.wav [FILE ..]: silences longer than 0.42 s inside a cut voice (start, length), from the loudness itself; also breaths and clicks right at cuts are easier to find with it"""
import sys, wave, numpy as np
for f in sys.argv[1:]:
    r=wave.open(f); sr=r.getframerate(); x=np.frombuffer(r.readframes(r.getnframes()),np.int16).astype(np.float32)/32768; h=sr//100; n=len(x)//h; e=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-6); e=np.convolve(e,np.ones(3)/3,'same'); sp=np.percentile(e,80); q=e<sp-24; o=[]; i=0
    while i<n:
        if q[i]:
            j=i
            while j<n and q[j]: j+=1
            if j-i>=42 and i>5 and j<n-5: o.append((i/100,(j-i)/100))
            i=j
        else: i+=1
    print(f.split('/')[-2],'speech level',round(float(sp)),'dB | silences:',' '.join(f'{a:.2f}s({b:.2f})' for a,b in o) or 'none over 0.42 s')
