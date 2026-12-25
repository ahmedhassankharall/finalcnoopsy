# handcut.py DIR [try OUT.jpg] : last repair by hand for single frames where a piece of the chair shows or a finger edge is ragged.
# DIR/handcut.json: {"frame": {"cut": [polygon, ..], "add": [polygon, ..]}}, coordinates of head.mp4 (recgrid.py shows them). add = belongs to the speaker, cut = background; cut wins.
# "try" only shows the recorded frames with the cut parts in lime (needs no cut-out files). Without it matte_a.mp4 / matte_fg.mp4 are changed (old ones in cut_before/).
import sys, os, json, subprocess, numpy as np, cv2
from pathlib import Path
d=sys.argv[1]; dry=sys.argv[3] if 'try' in sys.argv else None; dry=dry and os.path.abspath(dry); os.chdir(d); sys.argv=['short.py']; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import deglitch as D
def mask(L,b):
    m=np.zeros((D.H,D.W),np.uint8)
    for q in L: cv2.fillPoly(m,[np.round(np.float32(q)*16).astype(np.int32)],255,cv2.LINE_AA,4)
    return cv2.GaussianBlur(m.astype(np.float32),(0,0),b)
def cutjob(j):  # many frames where only something is removed: straight through the alpha video, nothing kept in memory
    k,f0,f1,Q=j; r=D.rd('matte_a.mp4',f0,f1-f0,'gray'); e=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','gray','-s',f'{D.W}x{D.H}','-r','30','-i','-','-c:v','libx264','-crf','9','-preset','veryfast','-g','15','-threads','1','-pix_fmt','yuv444p',f'dg_a{k:02d}.mp4'],stdin=subprocess.PIPE); T=[]
    for i in range(f0,f1):
        b=r.stdout.read(D.W*D.H)
        if i in Q: a=np.frombuffer(b,np.uint8).reshape(D.H,D.W); na=(a*(1-mask(Q[i]['cut'],.8)/255)).clip(0,255).round().astype(np.uint8); T.append((i,int(((a.astype(int)-na)>20).sum()))); b=na.tobytes()
        e.stdin.write(b)
    r.kill(); e.stdin.close(); assert e.wait()==0; return T
P=json.load(open('handcut.json')); fix={}; V=[]
if not dry and not any(q.get('add') for q in P.values()):
    from concurrent.futures import ProcessPoolExecutor
    n=len(json.load(open('matte_need.json'))); c=8; b=[n*i//c for i in range(c+1)]; Path('cut_before').mkdir(exist_ok=True); Q={int(k):v for k,v in P.items()}
    with ProcessPoolExecutor(3) as p: T=sum(p.map(cutjob,[(i,b[i],b[i+1],{k:v for k,v in Q.items() if b[i]<=k<b[i+1]}) for i in range(c)]),[])
    if len(T)<=40: [print('frame',i,'added 0 removed',x,'pixels') for i,x in T]
    else: print(len(T),'frames, removed on average',int(np.mean([x for _,x in T])),'pixels, most',max((x,i) for i,x in T))
    Path('dg.txt').write_text(''.join(f"file 'dg_a{i:02d}.mp4'\n" for i in range(c))); subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-i','dg.txt','-c','copy','dg_matte_a.mp4'],check=True); m=lambda x:int(subprocess.run(['ffprobe','-v','error','-count_packets','-select_streams','v:0','-show_entries','stream=nb_read_packets','-of','csv=p=0',x],capture_output=True,text=True).stdout.strip().strip(',')); assert m('dg_matte_a.mp4')==m('matte_a.mp4')
    import shutil; os.replace('matte_a.mp4','cut_before/matte_a.mp4'); shutil.copy('matte_fg.mp4','cut_before/matte_fg.mp4'); os.replace('dg_matte_a.mp4','matte_a.mp4'); [os.remove(f'dg_a{i:02d}.mp4') for i in range(c)]; os.remove('dg.txt'); Path('holes.json').write_text(json.dumps(sorted(Q))); print('written'); sys.exit()
for k,q in P.items():
    i=int(k); o=D.one('head.mp4',i,'rgb24',3); add=mask(q.get('add',[]),.9); cut=mask(q.get('cut',[]),.8)
    if dry:
        c=(cut/255)[...,None]; e=(cv2.morphologyEx((add>127).astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8))>0)[...,None]; v=(o*(1-c)+np.array([120,200,40])*c); v=np.where(e,[255,0,0],v).clip(0,255).astype(np.uint8)
        X=np.float32([p for z in q.values() for g in z for p in g]); x,y=(int(max(0,X[:,j].mean()-110)) for j in (0,1)); v=cv2.resize(np.ascontiguousarray(v[y:y+220,x:x+220]),None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC); cv2.putText(v,k,(8,30),0,1,(255,0,255),2); V.append(v); continue
    import short as s
    a=D.one('matte_a.mp4',i,'gray',1); f=D.one('matte_fg.mp4',i,'rgb24',3).astype(np.float32); na=(np.maximum(a.astype(np.float32),add)*(1-cut/255)).clip(0,255).round().astype(np.uint8); up=(na.astype(int)-a.astype(int))>20
    if up.any():
        s.person(o.tobytes(),a[None,None].astype(np.float32)/255); col=np.asarray(s.colour((o.astype(np.float32)/255).transpose(2,0,1)[None],na)).reshape(D.H,D.W,3).astype(np.float32); v=cv2.GaussianBlur(cv2.dilate(up.astype(np.float32),D.K(5)),(0,0),1.0)[...,None]; f=f*(1-v)+col*v
    fix[i]=(i,na.tobytes(),f.clip(0,255).round().astype(np.uint8).tobytes()); print('frame',i,'added',int(up.sum()),'removed',int(((a.astype(int)-na)>20).sum()),'pixels')
if dry:
    c=6; V+=[np.zeros_like(V[0])]*(-len(V)%c); cv2.imwrite(dry,np.vstack([np.hstack(V[j:j+c]) for j in range(0,len(V),c)])[...,::-1],[1,90]); sys.exit()
from concurrent.futures import ProcessPoolExecutor
n=len(json.load(open('matte_need.json'))); c=8; b=[n*i//c for i in range(c+1)]; Path('cut_before').mkdir(exist_ok=True)
with ProcessPoolExecutor(4) as p: list(p.map(D.write,[(i,b[i],b[i+1],{k:v for k,v in fix.items() if b[i]<=k<b[i+1]}) for i in range(c)]))
for t,o in (('a','matte_a.mp4'),('f','matte_fg.mp4')):
    Path('dg.txt').write_text(''.join(f"file 'dg_{t}{i:02d}.mp4'\n" for i in range(c))); subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-i','dg.txt','-c','copy',f'dg_{o}'],check=True); os.replace(o,f'cut_before/{o}'); os.replace(f'dg_{o}',o); [os.remove(f'dg_{t}{i:02d}.mp4') for i in range(c)]
os.remove('dg.txt'); Path('holes.json').write_text(json.dumps(sorted(fix))); print('written')
