"""Both ears: recorded frame next to the finished cut-out.
python3 ear_pairs.py DIR OUT.jpg t1 t2 ..      DIR = folder of the video (head.mp4, matte_a.mp4, matte_fg.mp4)"""
import subprocess,sys,json,numpy as np;from PIL import Image,ImageDraw
d,o=sys.argv[1:3];V=[]
def g(f,t,p,c):
    q=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','json',f],capture_output=True,text=True).stdout)['streams'][0];w,h=q['width'],q['height']
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',f,'-frames:v','1','-f','rawvideo','-pix_fmt',p,'-'],capture_output=True).stdout,np.uint8).reshape(h,w,c).astype(np.float32)
for t in sys.argv[3:]:
    t=float(t)-.005;a=g(d+'/matte_a.mp4',t,'gray',1)/255;f=g(d+'/matte_fg.mp4',t,'rgb24',3);r=g(d+'/head.mp4',t,'rgb24',3);y=int(np.where((a[...,0]>.5).sum(1)>12)[0][0]);h=a[y+100:y+400,:,0].sum(0);cx=int((h*np.arange(1080)).sum()/h.sum());c=f*a+np.array([219,250,115])*(1-a)
    for sg in(-1,1):
        x0=cx-250 if sg<0 else cx+110
        for q in(r[:1440],c):
            v=Image.fromarray(q[y+230:y+470,x0:x0+140].clip(0,255).astype(np.uint8)).resize((420,720),3);ImageDraw.Draw(v).text((6,4),f'{t:.2f} {"L" if sg<0 else "R"}',fill='red');V.append(v)
O=Image.new('RGB',(len(V)*424,720),'#777')
for i,v in enumerate(V):O.paste(v,(i*424,0))
O.resize((O.width*3//4,540)).save(o,quality=92)
