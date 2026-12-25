# holeview.py DIR OUT frame:x:y .. : 200 x 200 px around the place: recording, before (cut_before), now; on lime
import subprocess, sys, numpy as np; from PIL import Image, ImageDraw
d,o=sys.argv[1:3]; V=[]
g=lambda f,p,c,i,x,y: np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',f'{max(0,(i-.5)/30):.4f}','-i',f,'-frames:v','1','-vsync','0','-vf',f'crop=200:200:{x}:{y}','-f','rawvideo','-pix_fmt',p,'-'],capture_output=True).stdout,np.uint8).reshape(200,200,c)
for q in sys.argv[3:]:
    i,x,y=map(int,q.split(':')); x=min(max(0,x-80),880); y=min(max(0,y-80),1240); L=[g(d+'/head.mp4','rgb24',3,i,x,y)]
    for b in ('/cut_before',''):
        a=g(d+b+'/matte_a.mp4','gray',1,i,x,y).astype(np.float32)/255; f=g(d+b+'/matte_fg.mp4','rgb24',3,i,x,y).astype(np.float32); L.append((f*a+np.float32([202,242,62])*(1-a)).clip(0,255).astype(np.uint8))
    v=Image.new('RGB',(300,910),'red')
    for k,c in enumerate(L): v.paste(Image.fromarray(c).resize((300,300),Image.LANCZOS),(0,k*304))
    ImageDraw.Draw(v).text((4,4),f'{i} ({i/30:.2f} s)',fill='red'); V.append(v)
O=Image.new('RGB',(len(V)*306,910),'red'); [O.paste(v,(k*306,0)) for k,v in enumerate(V)]; O.save(o,quality=91); print(O.size)
