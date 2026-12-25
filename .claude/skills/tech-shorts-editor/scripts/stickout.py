# stickout.py VIDEO OUT.jpg : finished video with the green studio: dark or grey pieces that stick out beside the head or shoulders (pieces of the chair, smudges). Prints the times and shows them; fingers are left out (skin colour).
import sys, subprocess, numpy as np, cv2
v,o=sys.argv[1:3]; X0,Y0,W,H=40,980,1000,880; w,h=W//2,H//2
p=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-i',v,'-vf',f'crop={W}:{H}:{X0}:{Y0},scale={w}:{h}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)); hit={}; i=-1
while True:
    b=p.stdout.read(w*h*3); i+=1
    if len(b)<w*h*3: break
    f=np.frombuffer(b,np.uint8).reshape(h,w,3); g=f.astype(np.int16); gl=cv2.GaussianBlur(f,(0,0),1.0).astype(np.int16); green=((gl[...,1]-gl[...,0]>=2)&(gl[...,1]-gl[...,2]>=4)); r=green[75:150]
    c1=g[75:150,30:130].mean((0,2)); c2=g[75:150,-130:-30].mean((0,2))
    if r[:,30:130].mean()<.9 or r[:,-130:-30].mean()<.9 or np.abs(np.diff(c1,2)).mean()<.12 or r[:,170:330].mean()>.75: continue   # no large speaker window with slats in this frame
    m=(~green).astype(np.uint8); m[:, :14]=0; m[:, -14:]=0; m=cv2.medianBlur(m,3); t=m&(1-cv2.morphologyEx(m,cv2.MORPH_OPEN,K)); t=cv2.morphologyEx(t,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,L,T,C=cv2.connectedComponentsWithStats(t)
    for j in range(1,n):
        x,y,a,c,s=T[j]
        if s<45 or min(a,c)<5 or y<70 or y>330: continue
        q=g[L==j].mean(0); d=q.sum()/3
        if q[0]-q[2]>26 and d>70: continue   # skin
        hit.setdefault(i,[]).append((int(s),int(C[j][0]*2+X0),int(C[j][1]*2+Y0),f.copy() if not hit.get(i) else None))
G=[]
for i in sorted(hit): (G.append([i,i]) if not G or i-G[-1][1]>3 else G[-1].__setitem__(1,i))
print(v.split('/')[-1],len(hit),'frames:',' '.join(f'{a/30:.2f}-{b/30:.2f}' for a,b in G)[:700]); S=[]
for a,b in sorted(G,key=lambda z:-max(max(x[0] for x in hit[k]) for k in hit if z[0]<=k<=z[1]))[:18]:
    k=max((k for k in hit if a<=k<=b),key=lambda k:max(x[0] for x in hit[k])); s,x,y,_=max(hit[k]); f=hit[k][0][3]; cx,cy=(x-X0)//2,(y-Y0)//2; x0=min(max(cx-60,0),w-120); y0=min(max(cy-60,0),h-120); c=cv2.resize(f[y0:y0+120,x0:x0+120],None,fx=2.5,fy=2.5,interpolation=cv2.INTER_CUBIC); cv2.putText(c,f'{k} {s}',(5,20),0,.6,(255,255,0),2); S.append(c)
if S: S+=[np.zeros_like(S[0])]*(-len(S)%9); cv2.imwrite(o,np.vstack([np.hstack(S[j:j+9]) for j in range(0,len(S),9)])[...,::-1],[1,88])
