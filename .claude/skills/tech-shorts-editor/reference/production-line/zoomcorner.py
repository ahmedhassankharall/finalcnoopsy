# zoomcorner.py DIR OUT x0 y0 w h zoom t.. : cut-out on the wall colour (below) and recording (above), enlarged
import subprocess, sys, numpy as np; from PIL import Image, ImageDraw
d, o = sys.argv[1:3]; x0, y0, w, h, z = map(int, sys.argv[3:8]); T = [float(x) for x in sys.argv[8:]]; W, H = 1080, 1440; V = []
g = lambda f, p, c, t: np.frombuffer(subprocess.run(['ffmpeg','-v','error']+(['-ss',f'{t-.0166:.4f}'] if t > .02 else [])+['-i',f,'-frames:v','1','-vf',f'crop={w}:{h}:{x0}:{y0}','-f','rawvideo','-pix_fmt',p,'-'],capture_output=True).stdout,np.uint8).reshape(h,w,c)
for t in T:
    a=g(d+'/matte_a.mp4','gray',1,t).astype(np.float32)/255; f=g(d+'/matte_fg.mp4','rgb24',3,t).astype(np.float32); r=g(d+'/head.mp4','rgb24',3,t); c=(f*a+np.float32([52,62,42])*(1-a)).clip(0,255).astype(np.uint8)
    q=Image.new('RGB',(w*z,h*z*2+6),'red'); q.paste(Image.fromarray(r).resize((w*z,h*z),Image.LANCZOS),(0,0)); q.paste(Image.fromarray(c).resize((w*z,h*z),Image.LANCZOS),(0,h*z+6)); ImageDraw.Draw(q).text((4,4),f'{t:.2f}',fill='red'); V.append(q)
O=Image.new('RGB',(sum(v.width+6 for v in V),V[0].height),'red'); x=0
for v in V: O.paste(v,(x,0)); x+=v.width+6
O.save(o,quality=92); print(O.size)
