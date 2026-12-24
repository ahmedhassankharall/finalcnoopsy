# python3 -I zoomcheck.py DIR OUT.jpg t1 t2 .. : cut-out at full size, on lime and on dark green, head area
import sys,subprocess,numpy as np;from PIL import Image,ImageDraw;from concurrent.futures import ThreadPoolExecutor
d,o,Ts=sys.argv[1],sys.argv[2],[float(x) for x in sys.argv[3:]]
g=lambda f,t,p,c:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',f,'-frames:v','1','-f','rawvideo','-pix_fmt',p,'-'],capture_output=True).stdout,np.uint8).reshape(1440,1080,c).astype(np.float32)
def one(t):
    a=g(d+'/matte_a.mp4',t,'gray',1)/255;f=g(d+'/matte_fg.mp4',t,'rgb24',3);y=int(np.where((a[...,0]>.5).sum(1)>12)[0][0]);h=a[y+100:y+400,:,0].sum(0);cx=int((h*np.arange(1080)).sum()/h.sum());x0=max(0,min(1080-640,cx-320));q=[]
    for col in((219,250,115),(58,66,48)):q.append((f*a+np.array(col)*(1-a))[max(0,y-20):max(0,y-20)+700,x0:x0+640])
    v=Image.fromarray(np.vstack(q).clip(0,255).astype(np.uint8));ImageDraw.Draw(v).text((6,4),f'{t:.2f}',fill='red');return v
with ThreadPoolExecutor(3) as p:V=list(p.map(one,Ts))
O=Image.new('RGB',(len(V)*646,1400),'#777');[O.paste(v,(i*646,0)) for i,v in enumerate(V)];O.save(o,quality=92)
