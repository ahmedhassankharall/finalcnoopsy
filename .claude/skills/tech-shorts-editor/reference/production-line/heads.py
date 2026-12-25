# heads.py DIR OUT t.. : cut-out head to collar on the wall colour, side by side
import subprocess, sys, numpy as np; from PIL import Image, ImageDraw
d, o, T = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3:]]; W, H = 1080, 1440; V = []
g = lambda f, p, c, t: np.frombuffer(subprocess.run(['ffmpeg','-v','error']+(['-ss',f'{t-.0166:.4f}'] if t > .02 else [])+['-i',f,'-frames:v','1','-vf',f'scale={W}:{H}:flags=lanczos','-f','rawvideo','-pix_fmt',p,'-'],capture_output=True).stdout,np.uint8).reshape(H,W,c)
for t in T:
    a, f = g(d+'/matte_a.mp4','gray',1,t).astype(np.float32)/255, g(d+'/matte_fg.mp4','rgb24',3,t)
    if ((a[...,0] > .5).sum(1) > 60).sum() < 50: continue          # full-screen scene, no speaker
    m = Image.fromarray((f*a+np.array([52,66,44.])*(1-a)).astype(np.uint8)); r = np.where((a[...,0] > .5).sum(1) > 60)[0]; ty = int(r[0]); cx = int(np.median(np.where(a[ty+200:ty+400,:,0] > .5)[1])); m = m.crop((cx-330, ty-40, cx+330, ty+760)).resize((495, 600), Image.LANCZOS); ImageDraw.Draw(m).text((6, 6), f'{t:.2f}', fill='yellow'); V.append(m)
c = min(6, len(V)); O = Image.new('RGB', (c*499, -(-len(V)//c)*604), 'red'); [O.paste(v, (i%c*499, i//c*604)) for i, v in enumerate(V)]; O.save(o, quality=91); print(O.size)
