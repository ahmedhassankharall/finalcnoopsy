#!/usr/bin/env python3
"""Is a word cut off at a cut? Loudness of the last / first 45 ms of every kept piece against the speech level, and how loud the recording goes on right outside of it.
python3 clip_check.py DIR ..     needs segs.json and raw.mp4 (or the joined recording); listed: loud right at the border AND loud outside = the cut goes through a word"""
import sys, json, subprocess, numpy as np
for d in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',d+'/raw.mp4','-vn','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768; q=[(round(a*30)/30,round(b*30)/30) for a,b in json.load(open(d+'/segs.json'))]; lv=lambda t0,t1: 20*np.log10(np.sqrt((x[max(0,int(t0*16000)):int(t1*16000)]**2).mean()+1e-12)); sp=np.percentile([lv(a+i*.05,a+i*.05+.05) for a,b in q for i in range(int((b-a)/.05))],75); o=[]; t=0
    for i,(a,b) in enumerate(q):
        for n,(u,v,w,z) in dict(start=(a,a+.045,a-.06,a-.005),end=(b-.045,b,b+.005,b+.06)).items():
            if (i==0 and n=='start'): continue
            k,m=lv(u,v)-sp,lv(w,z)-sp
            if k>-14 and m>-14: o.append((round(min(k,m)),f"{t if n=='start' else t+b-a:.2f}s {n} ({k:.0f}/{m:.0f} dB)"))
        t+=b-a
    o.sort(reverse=True); print(d.rstrip('/').split('/')[-1],len(q),'pieces |',' '.join(s for _,s in o[:6]) or 'no word touched',flush=True)
