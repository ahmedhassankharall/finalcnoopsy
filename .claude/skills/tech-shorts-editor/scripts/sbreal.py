# python3 sbreal.py OUT.jpg TITLE stand1.png stand2.png (in a video folder): storyboard, the finished state of every scene with the real speaker of this recording
import sys,os;sys.path.insert(0,'/home/user/finalcnoopsy/.claude/skills/tech-shorts-editor/scripts');O,NAME,ST=sys.argv[1],sys.argv[2],sys.argv[3:];sys.argv=['short.py']
import short as s,numpy as np;from PIL import Image,ImageDraw,ImageFont
sys.modules['short']=s;SP=[]
for f in ST:m=Image.open(f).convert('RGBA');SP.append((m,*s.measure(np.asarray(m.getchannel('A')))))
F=s.Film();V=[]
for i,sc in enumerate(F.sc):
    d=F.st[i+1]-F.st[i];V.append(s.paint(sc,SP[i%len(SP)],max(0,d-.12),d,F.pl).convert('RGB').resize((432,768),Image.LANCZOS))
if F.sheet:s.sheet_frames(F.m);V.append(F.frame(F.total-.15,SP[0]).convert('RGB').resize((432,768),Image.LANCZOS))
c=6;r=-(-len(V)//c);W=c*444+12;o=Image.new('RGB',(W,r*(768+58)+110),'#161616');d=ImageDraw.Draw(o);T=lambda z:ImageFont.truetype('/home/user/finalcnoopsy/.claude/skills/tech-shorts-editor/fonts/Poppins-Bold.ttf',z)
d.text((16,18),NAME,font=T(54),fill='#CAF23E');d.text((W-16,34),f'{F.total:.0f} seconds',font=T(34),fill='#B9BDB0',anchor='ra')
for i,v in enumerate(V):x,y=12+i%c*444,110+i//c*826;o.paste(v,(x,y));d.text((x+4,y+772),str(i+1),font=T(32),fill='white')
o.save(O,quality=90);print(O[-22:],o.size,len(V))
