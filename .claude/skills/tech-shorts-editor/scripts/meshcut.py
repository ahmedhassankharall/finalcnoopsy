# meshcut.py DIR left|right X0 Y0 X1 Y1 [try OUT.jpg frame ..] [min=25] : finds the strip of the CHAIR (bluish woven mesh) that stays beside the neck, inside the box X0 Y0 X1 Y1 of head.mp4,
# and writes DIR/handcut.json with the parts to cut for all frames where the cut-out still contains it. The beard is brownish, the chair bluish with a strong pattern. Then: handcut.py DIR (or handcut.sh with KEEP=1).
import sys, os, json, subprocess, numpy as np, cv2
COUNT='count' in sys.argv; sys.argv=[a for a in sys.argv if a!='count']  # count: only report, write nothing
d,side=sys.argv[1:3]; x0,y0,x1,y1=map(int,sys.argv[3:7]); R=sys.argv[7:]; mn=next((int(a[4:]) for a in R if a.startswith('min=')),25); R=[a for a in R if not a.startswith('min=')]; dry=R[1] if R[:1]==['try'] else None; F=list(map(int,R[2:])) if dry else None; w,h=x1-x0,y1-y0
def mesh(v):
    f=v.astype(np.float32); s=cv2.GaussianBlur(f,(0,0),1.8); q=(s[...,0]-s[...,2])/(s.sum(-1)/3+12); l=f.sum(-1)/3; g=lambda z,k:cv2.GaussianBlur(z,(0,0),k); sd=np.sqrt(np.maximum(g(l*l,2.6)-g(l,2.6)**2,0)); bright=cv2.dilate((l>168).astype(np.uint8),np.ones((3,3),np.uint8))
    solid=(q<-.22).astype(np.uint8); m=(((q<.06)&(sd>13))|(q<-.06)).astype(np.uint8)&(1-bright); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))&(1-bright); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))
    n,L,T,_=cv2.connectedComponentsWithStats(m); k=np.zeros_like(m)
    for i in range(1,n):
        if (solid[L==i]).sum()>150: k|=(L==i).astype(np.uint8)
    lb=g(l,.7)
    for _ in range(8):  # dark corner between the mesh and the collar
        t=np.zeros_like(k); t[1:]=k[:-1]; k|=t&(lb<88).astype(np.uint8)&(1-bright)
    return k,None
def frames(p,pix,c,sel=None):
    a=subprocess.Popen(['ffmpeg','-v','error','-i',p,'-vf',f'crop={w}:{h}:{x0}:{y0}','-vsync','0','-f','rawvideo','-pix_fmt',pix,'-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL); i=0
    while True:
        b=a.stdout.read(w*h*c)
        if len(b)<w*h*c: return
        yield i,np.frombuffer(b,np.uint8).reshape(h,w,c); i+=1
def polys(m): return [(p[:,0]+[x0,y0]).tolist() for p in cv2.findContours(cv2.resize(m,None,fx=1,fy=1),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0] if cv2.contourArea(p)>25]
os.chdir(d)
if dry:
    V=[]
    for i,v in frames('head.mp4','rgb24',3):
        if i>max(F): break
        if i in F:
            k,_=mesh(v); o=v.copy(); c=cv2.resize(o,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC); p=cv2.findContours(cv2.resize(k,None,fx=3,fy=3,interpolation=cv2.INTER_NEAREST),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]; c=np.ascontiguousarray(c); cv2.drawContours(c,p,-1,(90,255,0),1); cv2.putText(c,str(i),(6,26),0,.9,(255,0,255),2); V.append(c)
    n=6; V+=[np.zeros_like(V[0])]*(-len(V)%n); cv2.imwrite(dry,np.vstack([np.hstack(V[j:j+n]) for j in range(0,len(V),n)])[...,::-1],[1,90]); sys.exit()
P={}; N=[]
for (i,v),(_,a) in zip(frames('head.mp4','rgb24',3),frames('matte_a.mp4','gray',1)):
    k,_=mesh(v); n=int((cv2.erode((a[...,0]>120).astype(np.uint8),np.ones((5,5),np.uint8))&k).sum()); N.append(n)
    if n>=mn: P[str(i)]=dict(cut=polys(k))
COUNT or json.dump(P,open('handcut.json','w')); G=[]; [G.append([i,i]) if not G or i-G[-1][1]>1 else G[-1].__setitem__(1,i) for i in map(int,P)]
print(os.path.basename(d.rstrip('/')),len(P),'frames with chair beside the neck:',' '.join(f'{a/30:.2f}-{b/30:.2f}' for a,b in G)[:1500]); print('largest',max(N or [0]),'px at',np.argmax(N or [0])/30)
