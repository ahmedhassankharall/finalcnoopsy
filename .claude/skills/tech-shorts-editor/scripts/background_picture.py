"""The studio wall behind the speaker as a picture of its own (asked for by the user, 24 December 2026), drawn like `plate` in short.py but in any size.
python3 background_picture.py OUTDIR      writes studio_background_9x16_4K.png and studio_background_16x9_4K.png"""
import sys,importlib.util,numpy as np;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import cards as C,cv2;from PIL import Image,ImageFilter
LIME='#CAF23E'
def wall(W,H,out,top="#30342A",bottom="#0E100C",tube=.86,uw=1100,tube_y=(60,820),lamp_y=330,x0=0,seed=3):
    k=W/uw;uh=H/k;x,y=np.meshgrid((np.arange(W)+.5)/k,(np.arange(H)+.5)/k);x=x+x0;full=uw+2*x0 if x0 else uw;t,b=np.array(C.rgb(top),np.float32),np.array(C.rgb(bottom),np.float32)
    m=cv2.resize(np.asarray(C.gradient(1100,1300,top,bottom).convert('RGB'),np.float32),(W,H),interpolation=cv2.INTER_CUBIC);p=(x%46)/46;m*=(.62+.5*np.clip(np.sin(p*np.pi),0,1)**.6*(p<.80))[...,None].astype(np.float32)
    cx=x0+uw/2;lamp=np.exp(-(((x-cx)/(520*uw/1100))**2+((y-lamp_y)/(430*uh/1300))**2));m+=(lamp[...,None]*np.array([58,62,50],np.float32)*(1.0 if sum(C.rgb(top))<330 else .8)).astype(np.float32)
    lx=x0+uw*tube;d=np.abs(x-lx);y0,y1=tube_y;c=(y0+y1)/2;hl=(y1-y0)/2;lime=np.array(C.rgb(LIME),np.float32);fall=np.exp(-d/75)*np.clip(1-np.maximum(0,np.abs(y-c)-hl)/260,0,1);m+=(fall[...,None]*lime*.40).astype(np.float32)
    m=np.where(((d<7)&(y>y0)&(y<y1))[...,None],np.array([240,255,190],np.float32),m);v=1-.35*(((x-cx)/(uw*.75))**2+((y-uh*.42)/(uh*.9))**2);m*=np.clip(v,.4,1)[...,None].astype(np.float32)
    r=5*k;m=cv2.GaussianBlur(m,(0,0),r);m+=np.random.default_rng(1).normal(0,.8,m.shape[:2])[...,None]
    Image.fromarray(m.clip(0,255).round().astype(np.uint8)).save(out,**(dict(quality=97,subsampling=0) if out.endswith('jpg') else {}));print(out,W,H)
if __name__=='__main__':
    o=sys.argv[1];P=dict(top="#4F5644",bottom="#1A1D16",tube=.90)
    wall(2160,3840,o+'/studio_background_9x16_4K.png',uw=1100,tube_y=(60,1240),lamp_y=520,**P);wall(3840,2160,o+'/studio_background_16x9_4K.png',uw=2311,tube_y=(60,820),lamp_y=430,**dict(P,tube=.88))
