# python3 zoom.py OUT.jpg t1 t2 ..  (in a video folder): recorded frame | cut-out on lime | on the studio wall, from the ears to the shoulders, 2 px per px
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));o,ts=sys.argv[1],[float(x) for x in sys.argv[2:]];sys.argv=['short.py']
import short as s,numpy as np;from PIL import Image,ImageDraw
ses=s.session(2);R=[]
for t in ts:
    rd=s.reader(max(0,s.T(t)-.27),'head.mp4',s.RW,s.RH);r=s.ZERO
    for i in range(9):b=rd.stdout.read(s.RW*s.RH*3);f,p,r=s.rvm(ses,b,r)
    rd.kill();a=p[0,0];c=s.colour(f,a*255)/255.;ty,cx=s.measure((a*255).astype(np.uint8));raw=np.frombuffer(b,np.uint8).reshape(s.RH,s.RW,3)/255.
    x0,y0=int(cx)-330,max(0,ty-30);V=[raw]+[c*a[...,None]+np.array(g)*(1-a[...,None]) for g in((.86,.98,.45),(.33,.38,.27))]
    w=Image.new('RGB',(660*3,700));[w.paste(Image.fromarray((v[y0:y0+700,max(0,x0):x0+660]*255).clip(0,255).astype(np.uint8)),(660*i,0)) for i,v in enumerate(V)];ImageDraw.Draw(w).text((8,6),str(t),fill='red');R.append(w)
O=Image.new('RGB',(1980,700*len(R)))
for i,w in enumerate(R):O.paste(w,(0,700*i))
O.save(o,quality=92)
