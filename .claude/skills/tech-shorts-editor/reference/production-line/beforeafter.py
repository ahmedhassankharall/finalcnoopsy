# beforeafter.py DIR OUT x0 y0 w h zoom t.. : recording, cut-out before the repair (cut_before), cut-out now
import subprocess, sys, numpy as np; from PIL import Image, ImageDraw
d, o = sys.argv[1:3]; x0, y0, w, h, z = map(int, sys.argv[3:8]); T = [float(x) for x in sys.argv[8:]]; V = []
g = lambda f, p, c, t: np.frombuffer(subprocess.run(['ffmpeg','-v','error']+(['-ss',f'{t-.0166:.4f}'] if t > .02 else [])+['-i',f,'-frames:v','1','-vf',f'crop={w}:{h}:{x0}:{y0}','-f','rawvideo','-pix_fmt',p,'-'],capture_output=True).stdout,np.uint8).reshape(h,w,c)
for t in T:
    L=[g(d+'/head.mp4','rgb24',3,t)]
    for b in ('/cut_before',''):
        a=g(d+b+'/matte_a.mp4','gray',1,t).astype(np.float32)/255; f=g(d+b+'/matte_fg.mp4','rgb24',3,t).astype(np.float32); L.append((f*a+np.float32([202,242,62])*(1-a)).clip(0,255).astype(np.uint8))
    q=Image.new('RGB',(int(w*z/10),int(h*z/10)*3+8),'red')
    for k,v in enumerate(L): q.paste(Image.fromarray(v).resize((int(w*z/10),int(h*z/10)),Image.LANCZOS),(0,k*(int(h*z/10)+4)))
    ImageDraw.Draw(q).text((4,4),f'{t:.2f}',fill='red'); V.append(q)
O=Image.new('RGB',(sum(v.width+4 for v in V),V[0].height),'red'); x=0
for v in V: O.paste(v,(x,0)); x+=v.width+4
O.save(o,quality=90); print(O.size)
