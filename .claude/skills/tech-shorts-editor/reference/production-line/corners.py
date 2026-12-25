# corners.py DIR OUT t.. : both corners between neck and shoulder of the cut-out (left, right) on the wall colour, found automatically, enlarged 3x
import subprocess, sys, numpy as np; from PIL import Image, ImageDraw
d, o = sys.argv[1:3]; T = [float(x) for x in sys.argv[3:]]; W, H = 1080, 1440; V = []
g = lambda f, p, c, t: np.frombuffer(subprocess.run(['ffmpeg','-v','error']+(['-ss',f'{t-.0166:.4f}'] if t > .02 else [])+['-i',f,'-frames:v','1','-f','rawvideo','-pix_fmt',p,'-'],capture_output=True).stdout,np.uint8).reshape(H,W,c)
for t in T:
    a = g(d+'/matte_a.mp4','gray',1,t)[...,0].astype(np.float32)/255; A = a > .5
    if (A.sum(1) > 60).sum() < 50: continue
    f = g(d+'/matte_fg.mp4','rgb24',3,t).astype(np.float32); ty = int(np.where(A.sum(1) > 60)[0][0]); mid = int(np.median(np.where(A[ty+200:ty+400])[1])); m = (f*a[...,None]+np.float32([52,66,44])*(1-a[...,None])).clip(0,255).astype(np.uint8); q = Image.new('RGB',(2*390+6,360),'red')
    for k, sg in enumerate((-1, 1)):
        r0, r1 = ty+400, min(H-60, ty+640); e = np.array([(~(A[y, mid::-1] if sg < 0 else A[y, mid:])).argmax() for y in range(r0, r1)]); y = r0+int(e.argmin()); x = mid+sg*int(e.min()); cx = x+sg*25; q.paste(Image.fromarray(m[y-60:y+60, cx-65:cx+65]).resize((390,360),Image.LANCZOS),(k*396,0))
    ImageDraw.Draw(q).text((5,4),f'{t:.2f}',fill='yellow'); V.append(q)
c = 4; O = Image.new('RGB',(c*800,-(-len(V)//c)*370),'blue'); [O.paste(v,(i%c*800,i//c*370)) for i,v in enumerate(V)]; O.save(o,quality=90); print(O.size,len(V))
