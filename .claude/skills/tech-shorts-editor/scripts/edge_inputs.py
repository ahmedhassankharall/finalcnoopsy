"""Saves the inputs of edges.refine for one moment, so that new edge code can be tried out in one second.
In the folder of the video, with RVM_MODEL, PERSON_MODEL and FACE_MODEL set: python3 edge_inputs.py OUT.npz t      (name the file <video>_<t>.npz for edge_compare.py)"""
import sys,os,numpy as np;K=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,K);O,t=sys.argv[1],float(sys.argv[2]);sys.argv=['short.py']
import short as s,edges as E
keep={};old=E.refine
def grab(img,a,prob,y0,ty,face,plate=None,key=True):
    keep.update(img=(img*255).astype(np.uint8),a=a.astype(np.float16),prob=prob.astype(np.float16),y0=y0,ty=ty,key=key,**{'f_'+k:np.asarray(v,np.float16 if k!='box' else int) for k,v in face.items()});return old(img,a,prob,y0,ty,face,plate,key)
E.refine=grab;ses=s.session();t0=max(0,t-.34);rd=s.reader(t0,'head.mp4',s.RW,s.RH);r=s.ZERO
for _ in range(round((t-t0)*30)+1):b=rd.stdout.read(s.RW*s.RH*3);f,p,r=s.rvm(ses,b,r)
rd.kill();np.savez(O,**keep)
