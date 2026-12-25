# tails.py DIR .. : new cut list with complete word endings -> segs_new.json, and the voice of it -> voice_new.wav (nothing else is touched)
import sys, os, json, subprocess, wave, numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import tail_check as T
SKIP={('hpower',88.17),('nothing',305.33)}
for d in sys.argv[1:]:
    n=d.rstrip('/').split('/')[-1]; raw=json.load(open(d+'/segs.json')); q=[[round(a*30)/30,round(b*30)/30] for a,b in raw]; sp,quiet,o=T.look(d); ch=[]
    for t,side,p,j,v in o:
        if (n,p) in SKIP: continue
        k=min(range(len(q)),key=lambda i: abs(q[i][1 if side=='END' else 0]-p))
        if side=='END': m=q[k][1]; q[k][1]=round((q[k][1]+j)*30+.3)/30; ch.append(f'{t}s end +{q[k][1]-m:.2f}')
        elif v>=-16: m=q[k][0]; q[k][0]=round((q[k][0]-j)*30-.3)/30; ch.append(f'{t}s start -{m-q[k][0]:.2f}')
    r=[q[0]]
    for a,b in q[1:]:
        if a-r[-1][1]<.07: r[-1][1]=b; ch.append(f'joined at raw {a:.2f}')
        else: r.append([a,b])
    json.dump([[round(a,4),round(b,4)] for a,b in r],open(d+'/segs_new.json','w'))
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',d+'/raw.mp4','-vn','-ac','1','-ar','48000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32); y=[]
    for a,b in r: s=x[round(a*48000):round(b*48000)].copy(); m=600; s[:m]*=np.linspace(0,1,m); m=960; s[-m:]*=np.linspace(1,0,m); y.append(s)
    w=wave.open(d+'/voice_new.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes(np.concatenate(y).astype(np.int16).tobytes()); w.close()
    print(n,len(raw),'->',len(r),'pieces,',round(sum(b-a for a,b in raw),2),'->',round(sum(b-a for a,b in r),2),'s |',' ; '.join(ch) or 'unchanged',flush=True)
