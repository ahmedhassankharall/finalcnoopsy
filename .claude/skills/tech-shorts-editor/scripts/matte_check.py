# python3 matte_check.py DIR OUT.jpg n : n moments of the finished cut-out on lime, head to collar
import sys,subprocess,numpy as np,json;from PIL import Image,ImageDraw;from concurrent.futures import ThreadPoolExecutor
d,o,n=sys.argv[1],sys.argv[2],int(sys.argv[3]);D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',d+'/matte_a.mp4'],capture_output=True,text=True).stdout);V=[]
g=lambda f,t,p,c:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',f,'-frames:v','1','-f','rawvideo','-pix_fmt',p,'-'],capture_output=True).stdout,np.uint8).reshape(1440,1080,c).astype(np.float32)
on=np.where(np.array(json.load(open(d+'/matte_need.json'))))[0]          # only moments with the speaker on screen
def one(t):
    t=max(0,t);a=g(d+'/matte_a.mp4',t,'gray',1)/255;f=g(d+'/matte_fg.mp4',t,'rgb24',3);y=int(np.where((a[...,0]>.5).sum(1)>12)[0][0]);h=a[y+100:y+400,:,0].sum(0);cx=int((h*np.arange(1080)).sum()/h.sum());x0=max(0,min(1080-640,cx-320))
    c=(f*a+np.array([219,250,115])*(1-a))[max(0,y-20):max(0,y-20)+680,x0:x0+640];v=Image.fromarray(c.clip(0,255).astype(np.uint8)).resize((427,453));ImageDraw.Draw(v).text((6,4),f'{t:.1f}',fill='red');return v
with ThreadPoolExecutor(4) as p:V=list(p.map(one,on[np.linspace(6,len(on)-4,n).round().astype(int)]/30-.005))
k=8;O=Image.new('RGB',(k*427,-(-n//k)*453))
for i,v in enumerate(V):O.paste(v,(i%k*427,i//k*453))
O.save(o,quality=90)
