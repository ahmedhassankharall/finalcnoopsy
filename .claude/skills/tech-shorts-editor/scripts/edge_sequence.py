"""Like edge_inputs.py, but for n frames in a row: only a sequence shows flicker. In the folder of the video: python3 edge_sequence.py OUTPREFIX t n
Then run refine over the files in order without clearing _MEM and compare the outlines of neighbouring frames (above 3 px = flicker)."""
import sys,os,numpy as np;K=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,K);O,t,n=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]);sys.argv=['short.py']
import short as s,edges as E
keep={}
def grab(img,a,prob,y0,ty,face,plate=None,key=True):
    keep.update(img=(img*255).astype(np.uint8),a=a.astype(np.float16),prob=prob.astype(np.float16),y0=y0,ty=ty,key=key,**{'f_'+k:np.asarray(v,np.float16 if k!='box' else int) for k,v in face.items()});return img,a
E.refine=grab;ses=s.session();w=8;rd=s.reader(t-w/30,'head.mp4',s.RW,s.RH);r=s.ZERO
for i in range(w+n):
    b=rd.stdout.read(s.RW*s.RH*3);f,p,r=s.rvm(ses,b,r)
    if i>=w:np.savez(f'{O}_{i-w:02d}.npz',**keep)
rd.kill()
