# python3 onef.py OUT.png t (in a video folder): cut-out of one moment made new with the current code; left alpha, right on dark green
import sys,os,numpy as np;K='/home/user/finalcnoopsy/.claude/skills/tech-shorts-editor/scripts';sys.path.insert(0,K);O,t=sys.argv[1],float(sys.argv[2]);sys.argv=['short.py']
import short as s;from PIL import Image
ses=s.session();t0=max(0,t-.34);rd=s.reader(t0,'head.mp4',s.RW,s.RH);r=s.ZERO;n=round((t-t0)*30)
for _ in range(n+1):
    b=rd.stdout.read(s.RW*s.RH*3);f,p,r=s.rvm(ses,b,r)
rd.kill();a=(p[0,0]*255).round().astype(np.uint8);c=s.colour(f,a);k=a[...,None]/255.;v=(c*k+np.array([70,82,56])*(1-k)).astype(np.uint8);Image.fromarray(np.hstack([np.repeat(a[...,None],3,2),v])).save(O)
