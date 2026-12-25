# hands5.py DIR : five moments (seconds in the finished video) with the biggest hands in the cut-out, at least 4 s apart, only scenes in which he is seen big
import sys, os, json, subprocess, numpy as np; d=sys.argv[1]; os.chdir(d); sys.path.insert(0,'/home/user/finalcnoopsy/.claude/skills/tech-shorts-editor/scripts'); sys.argv=['short.py']; import short as s
F=s.Film(); need=json.load(open('matte_need.json')); w,h=135,180; P=[subprocess.Popen(['ffmpeg','-v','quiet','-i',f,'-vf',f"select='not(mod(n,5))',scale={w}:{h}:flags=area",'-vsync','0','-f','rawvideo','-pix_fmt',c,'-'],stdout=subprocess.PIPE) for f,c in (('matte_a.mp4','gray'),('matte_fg.mp4','rgb24'))]; R=[]
for k in range(0,len(need),5):
    a,f=P[0].stdout.read(w*h),P[1].stdout.read(w*h*3)
    if len(f)<w*h*3: break
    if not need[k]: continue
    a=np.frombuffer(a,np.uint8).reshape(h,w)>200; f=np.frombuffer(f,np.uint8).reshape(h,w,3).astype(int); r=np.where(a.sum(1)>8)[0]
    if len(r)<60: continue
    y=min(h-5,r[0]+92); q,m=f[y:],a[y:]; sk=(q[...,0]-q[...,2]>38)&(q[...,0]-q[...,1]>14)&(q[...,0]>70)&m; t=k/30; i=max(j for j,x in enumerate(F.st[:-1]) if x<=t+1e-6); R.append((int(sk.sum()),t,F.sc[min(i,len(F.sc)-1)].layout))
R=[x for x in R if x[2] in('stage','split')]; R.sort(reverse=True); o=[]
for v,t,l in R:
    if all(abs(t-u)>4 for u in o): o.append(t)
    if len(o)==5: break
print(' '.join(f'{t:.2f}' for t in sorted(o)))
