# python3 attime.py OUT.jpg raw1 raw2 .. (in a video folder): full frames at raw times with a stand-in speaker
import sys,os;sys.path.insert(0,'/home/user/finalcnoopsy/.claude/skills/tech-shorts-editor/scripts');O,Ts=sys.argv[1],[float(x) for x in sys.argv[2:]];sys.argv=['short.py']
import short as s,numpy as np;from PIL import Image,ImageDraw
sys.modules['short']=s;m=Image.open(os.environ['STANDIN']).convert('RGBA');sp=(m,*s.measure(np.asarray(m.getchannel('A'))));F=s.Film();V=[]
for t in Ts:
    q=s.T(t);i=max(k for k in range(len(F.sc)) if q>=F.st[k]-1e-6);v=s.paint(F.sc[i],sp,q-F.st[i],F.st[i+1]-F.st[i],F.pl).convert('RGB').resize((int(os.environ.get("AW",480)),int(int(os.environ.get("AW",480))*16/9)),Image.LANCZOS);ImageDraw.Draw(v).text((6,4),f'{t}',fill='red');V.append(v)
o=Image.new('RGB',(sum(v.width+6 for v in V),V[0].height+6),'#777');[o.paste(v,(i*(v.width+6),0)) for i,v in enumerate(V)];o.save(O,quality=92)
