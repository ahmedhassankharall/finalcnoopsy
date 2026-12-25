#!/usr/bin/env python3
"""Finds moments of the finished video that show nothing but the background for longer than 0.25 s.
python3 empty_check.py DIR ..      "whole page empty" is a mistake (a white flash): let the picture of the scene start with the scene; "upper half empty" up to about 0.5 s is fine"""
import subprocess, sys, numpy as np
for d in sys.argv[1:]:
    p=subprocess.Popen(['ffmpeg','-v','error','-i',d+'/final.mp4','-vf','scale=54:96:flags=area','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE); R=[];k=0
    while True:
        b=p.stdout.read(54*96)
        if len(b)<54*96: break
        x=np.frombuffer(b,np.uint8).reshape(96,54).astype(np.float32); u=x[2:38,3:51]; R.append((np.abs(np.diff(u,axis=1)).max()<9, np.abs(np.diff(x[2:94,3:51],axis=1)).max()<9)); k+=1
    R=np.array(R); out=[]
    for c,n in ((1,'whole page empty'),(0,'upper half empty')):
        i=0
        while i<len(R):
            if R[i,c]:
                j=i
                while j<len(R) and R[j,c]: j+=1
                if (j-i)>7: out.append(f'{n} {i/30:.2f}-{j/30:.2f} s ({(j-i)/30:.2f} s)')
                i=j
            else: i+=1
    print(d.rstrip('/').split('/')[-1],'|',' ; '.join(out) or 'nothing empty')
