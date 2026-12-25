# holeview1.py DIR OUT size frame:x:y .. : recording and cut-out (on lime), size x size px around the place
import subprocess, sys, numpy as np; from PIL import Image, ImageDraw
d,o=sys.argv[1:3]; Z=int(sys.argv[3]); V=[]
g=lambda f,p,c,i,x,y: np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',f'{max(0,(i-.5)/30):.4f}','-i',f,'-frames:v','1','-vsync','0','-vf',f'crop={Z}:{Z}:{x}:{y}','-f','rawvideo','-pix_fmt',p,'-'],capture_output=True).stdout,np.uint8).reshape(Z,Z,c)
for q in sys.argv[4:]:
    i,x,y=map(int,q.split(':')); x=min(max(0,x-Z//2),1080-Z); y=min(max(0,y-Z//2),1440-Z); r=g(d+'/head.mp4','rgb24',3,i,x,y); a=g(d+'/matte_a.mp4','gray',1,i,x,y).astype(np.float32)/255; f=g(d+'/matte_fg.mp4','rgb24',3,i,x,y).astype(np.float32); c=(f*a+np.float32([202,242,62])*(1-a)).clip(0,255).astype(np.uint8)
    v=Image.new('RGB',(400,804),'red'); v.paste(Image.fromarray(r).resize((400,400),Image.LANCZOS),(0,0)); v.paste(Image.fromarray(c).resize((400,400),Image.LANCZOS),(0,404)); ImageDraw.Draw(v).text((4,4),f'{i} ({i/30:.2f} s)',fill='red'); V.append(v)
O=Image.new('RGB',(len(V)*406,804),'red'); [O.paste(v,(k*406,0)) for k,v in enumerate(V)]; O.save(o,quality=91); print(O.size)
