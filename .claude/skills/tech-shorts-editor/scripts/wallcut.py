# wallcut.py DIR [x=150:290] [count] [try OUT.jpg] : for DARK shirts: pieces of the white wall that stay between arm and body -> DIR/handcut.json (then KEEP=1 handcut.sh). Only below the chin, only neutral bright spots with dark shirt or skin around.
# Buttons and finger nails are bright too: always give the x range of the gap (look at the try picture first).
import sys, os, json, subprocess, numpy as np, cv2
d=sys.argv[1]; dry=sys.argv[sys.argv.index('try')+1] if 'try' in sys.argv else None; dry=dry and os.path.abspath(dry); cnt='count' in sys.argv; XR=next(([int(z) for z in a[2:].split(':')] for a in sys.argv if a.startswith('x=')),[0,9999]); os.chdir(d); W,H=(int(x) for x in subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0','head.mp4'],capture_output=True,text=True).stdout.strip().strip(',').split(',')[:2]); y0=1080; h=H-y0
def fr(p,pix,c):
    a=subprocess.Popen(['ffmpeg','-v','error','-i',p,'-vf',f'crop={W}:{h}:0:{y0}','-vsync','0','-f','rawvideo','-pix_fmt',pix,'-'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    while True:
        b=a.stdout.read(W*h*c)
        if len(b)<W*h*c: return
        yield np.frombuffer(b,np.uint8).reshape(h,W,c)
P={}; V=[]; big=[]
for i,(v,a) in enumerate(zip(fr('head.mp4','rgb24',3),fr('matte_a.mp4','gray',1))):
    f=v.astype(np.int16); l=f.sum(-1)//3; m=((l>140)&(f.max(-1)-f.min(-1)<34)&(f[...,0]-f[...,2]<16)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    n,L,T,C=cv2.connectedComponentsWithStats(m); Q=[]
    for j in range(1,n):
        s=T[j,4]
        if s<25 or T[j,0]<=1 or T[j,0]+T[j,2]>=W-1 or T[j,2]>140: continue   # touches the picture edge: the wall outside the arms
        if not XR[0]<=C[j][0]<=XR[1]: continue
        k=L==j; ins=(a[...,0][k]>110).sum()
        if ins<20 or ins<.5*s: continue
        g=cv2.dilate(k.astype(np.uint8),np.ones((3,3),np.uint8)); g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); Q+=[(p[:,0]+[0,y0]).tolist() for p in cv2.findContours(g,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]]; big.append((int(ins),i,int(C[j][0]),int(C[j][1])+y0))
    if Q:
        P[str(i)]=dict(cut=Q)
        if dry and len(V)<400: x=int(np.mean([p[0] for q in Q for p in q])); y=int(np.mean([p[1] for q in Q for p in q]))-y0; x=min(max(x-80,0),W-160); y=min(max(y-80,0),h-160); o=v.copy(); cv2.polylines(o,[np.int32(q)-[0,y0] for q in Q],True,(120,255,0),1); o=cv2.resize(np.ascontiguousarray(o[y:y+160,x:x+160]),None,fx=2,fy=2); cv2.putText(o,str(i),(4,22),0,.7,(255,0,255),2); V.append(o)
G=[]; [G.append([i,i]) if not G or i-G[-1][1]>1 else G[-1].__setitem__(1,i) for i in map(int,P)]; print(len(P),'frames with wall inside the cut-out:',' '.join(f'{a/30:.2f}-{b/30:.2f}' for a,b in G)[:900]); print('largest:',sorted(big)[::-1][:6])
cnt or json.dump(P,open('handcut.json','w'))
if dry and V: V=[V[int(j)] for j in np.linspace(0,len(V)-1,min(24,len(V)))]; V+=[np.zeros_like(V[0])]*(-len(V)%8); cv2.imwrite(dry,np.vstack([np.hstack(V[j:j+8]) for j in range(0,len(V),8)])[...,::-1],[1,88])
