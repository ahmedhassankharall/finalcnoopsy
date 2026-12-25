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
    e=np.full(h,np.nan,np.float32)
    for y in range(h):
        c=np.flatnonzero(k[y] if side=='right' else k[y,::-1])
        if len(c)>3: e[y]=c[0]
    s1=cv2.GaussianBlur(f,(0,0),1.0); q1=(s1[...,0]-s1[...,2])/(s1.sum(-1)/3+12)
    return k,e,((g(l,.7)<92)&(bright==0)).astype(np.uint8)+2*((q1<.15)&(bright==0)).astype(np.uint8)  # 1 dark, 2 not skin
def neck(e):  # below the point where beard and neck meet, the edge goes straight down along the neck (there the collar hides the chair)
    e=e.copy(); ok=np.flatnonzero(~np.isnan(e))
    if len(ok)<12: return e
    v=np.array([np.nanmedian(e[max(0,y-3):y+4]) for y in ok]); r=ok[np.argmin(v)]; e[r:]=v.min()
    return e
def smooth(E):  # E: inner edges (x per row) of the frame and its neighbours -> one smooth edge: no bites into the beard, no jumps from frame to frame
    M=np.stack([neck(e) for e in E]); c=M[len(M)//2]; r=np.full(h,np.nan,np.float32); R=12
    for y in range(h):
        i0,i1=max(0,y-R),min(h,y+R+1); o=np.arange(i0,i1)-y; v2=c[i0:i1]; ok=~np.isnan(v2)
        if ok.sum()<8: continue
        x,z=o[ok],v2[ok]; d=np.subtract.outer(z,z)[np.triu_indices(len(z),4)]; g=np.subtract.outer(x,x)[np.triu_indices(len(z),4)]; sl=np.median(d/g); r[y]=np.nanmedian(M[:,i0:i1]-sl*o)  # median along the slope of the edge
    ok=~np.isnan(r)
    if ok.sum()<8: return r
    q=np.interp(np.arange(h),np.flatnonzero(ok),r[ok]).astype(np.float32); q=cv2.GaussianBlur(q[:,None],(0,0),2.5,borderType=cv2.BORDER_REPLICATE)[:,0]; q[~ok]=np.nan; return q
def cut(k,e,dark):  # chair right of the smooth edge; dark corners between mesh and collar are filled
    cool=dark>1; dark=dark&1; kk=k if side=='right' else k[:,::-1]; dd=dark if side=='right' else dark[:,::-1]; cc=cool if side=='right' else cool[:,::-1]; e=e.copy(); ok=np.flatnonzero(~np.isnan(e))
    X=np.arange(w)[None]; ed=np.where(np.isnan(e),w,e+.7)[:,None]; m=(kk>0)&(X>=ed); z=(X>=ed)&((kk>0)|((dd>0)&(X<ed+34))); n,L=cv2.connectedComponents(z.astype(np.uint8),connectivity=4); keep=np.unique(L[m]); m=np.isin(L,keep[keep>0])
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); return m if side=='right' else m[:,::-1].copy()
def frames(p,pix,c,sel=None):
    a=subprocess.Popen(['ffmpeg','-v','error','-i',p,'-vf',f'crop={w}:{h}:{x0}:{y0}','-vsync','0','-f','rawvideo','-pix_fmt',pix,'-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL); i=0
    while True:
        b=a.stdout.read(w*h*c)
        if len(b)<w*h*c: return
        yield i,np.frombuffer(b,np.uint8).reshape(h,w,c); i+=1
def polys(m): return [(p[:,0]+[x0,y0]).tolist() for p in cv2.findContours(cv2.resize(m,None,fx=1,fy=1),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0] if cv2.contourArea(p)>25]
os.chdir(d)
T=2; Q=[]; A=[]; out=[]
near=lambda i:not dry or any(abs(i-f)<=T for f in F)
for i,v in frames('head.mp4','rgb24',3):
    if dry and i>max(F)+T: break
    Q.append((*mesh(v),v if dry else None) if near(i) else None)
if dry:
    V=[]
    for i in F:
        k,e,dk,v=Q[i]; m=cut(k,smooth([Q[j][1] for j in range(max(0,i-T),min(len(Q),i+T+1))]),dk); c=cv2.resize(v,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC); al=cv2.GaussianBlur(cv2.resize(m*255,None,fx=3,fy=3),(0,0),2.4)[...,None]/255.; c=(c*(1-al)+np.array([120,200,40])*al).astype(np.uint8); c=np.ascontiguousarray(c); cv2.putText(c,str(i),(6,26),0,.9,(255,0,255),2); V.append(c)
    n=6; V+=[np.zeros_like(V[0])]*(-len(V)%n); cv2.imwrite(dry,np.vstack([np.hstack(V[j:j+n]) for j in range(0,len(V),n)])[...,::-1],[1,90]); sys.exit()
P={}; N=[]; C=[]
for i,a in frames('matte_a.mp4','gray',1):
    if i>=len(Q): break
    k,e,dk,_=Q[i]; m=cut(k,smooth([Q[j][1] for j in range(max(0,i-T),min(len(Q),i+T+1))]),dk); C.append(m); N.append(int((cv2.erode((a[...,0]>120).astype(np.uint8),np.ones((5,5),np.uint8))&m).sum()))
hit=np.array(N)>=mn; near=np.convolve(hit,np.ones(13),'same')>0   # also the neighbours, so that the edge does not jump
for i in np.flatnonzero(near): P[str(i)]=dict(cut=polys(C[i]))
COUNT or json.dump(P,open('handcut.json','w')); G=[]; [G.append([i,i]) if not G or i-G[-1][1]>1 else G[-1].__setitem__(1,i) for i in map(int,P)]
print(os.path.basename(d.rstrip('/')),len(P),'frames with chair beside the neck:',' '.join(f'{a/30:.2f}-{b/30:.2f}' for a,b in G)[:1500]); print('largest',max(N or [0]),'px at',np.argmax(N or [0])/30)
