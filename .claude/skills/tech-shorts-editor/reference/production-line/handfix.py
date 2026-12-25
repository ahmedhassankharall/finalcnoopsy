# handfix.py DIR : adds missing pieces of the speaker (polygons drawn by hand from the recording) in single frames; the list is in DIR/handfix.json: {"frame": [[x, y], ..]}
import sys, os, json, numpy as np, cv2, subprocess
from pathlib import Path
d=sys.argv[1]; dry='try' in sys.argv; os.chdir(d); sys.argv=['short.py']; sys.path.insert(0,'/home/user/finalcnoopsy/.claude/skills/tech-shorts-editor/scripts'); import deglitch as D, short as s
P=json.load(open('handfix.json')); n=len(json.load(open('matte_need.json'))); fix={}
for k,q in P.items():
    i=int(k); a=D.one('matte_a.mp4',i,'gray',1); f=D.one('matte_fg.mp4',i,'rgb24',3).astype(np.float32); o=D.one('head.mp4',i,'rgb24',3)
    m=np.zeros((D.H,D.W),np.uint8); cv2.fillPoly(m,[np.round(np.float32(q)*16).astype(np.int32)],255,cv2.LINE_AA,4); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),.9); na=np.maximum(a.astype(np.float32),m).clip(0,255).round().astype(np.uint8)
    s.person(o.tobytes(),a[None,None].astype(np.float32)/255); col=np.asarray(s.colour((o.astype(np.float32)/255).transpose(2,0,1)[None],na)).reshape(D.H,D.W,3).astype(np.float32); v=cv2.GaussianBlur(cv2.dilate(((na.astype(int)-a.astype(int))>20).astype(np.float32),D.K(5)),(0,0),1.0)[...,None]; fix[i]=(i,na.tobytes(),(f*(1-v)+col*v).clip(0,255).round().astype(np.uint8).tobytes()); print('frame',i,'added',int(((na.astype(int)-a)>60).sum()),'pixels')
if dry:
    from PIL import Image
    for i,(_,A,F) in fix.items():
        A=np.frombuffer(A,np.uint8).reshape(D.H,D.W,1)/255.; F=np.frombuffer(F,np.uint8).reshape(D.H,D.W,3); Image.fromarray((F*A+np.array([202,242,62])*(1-A)).astype(np.uint8)).save(f'/tmp/claude-0/s/400345259901/scratchpad/cg/hf_{i}.png')
    sys.exit()
from concurrent.futures import ProcessPoolExecutor
c=8; b=[n*i//c for i in range(c+1)]; Path('cut_before').mkdir(exist_ok=True)
with ProcessPoolExecutor(4) as p: list(p.map(D.write,[(i,b[i],b[i+1],{k:v for k,v in fix.items() if b[i]<=k<b[i+1]}) for i in range(c)]))
for t,o in (('a','matte_a.mp4'),('f','matte_fg.mp4')):
    Path('dg.txt').write_text(''.join(f"file 'dg_{t}{i:02d}.mp4'\n" for i in range(c))); subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-i','dg.txt','-c','copy',f'dg_{o}'],check=True); os.replace(o,f'cut_before/{o}'); os.replace(f'dg_{o}',o); [os.remove(f'dg_{t}{i:02d}.mp4') for i in range(c)]
os.remove('dg.txt'); print('written')
