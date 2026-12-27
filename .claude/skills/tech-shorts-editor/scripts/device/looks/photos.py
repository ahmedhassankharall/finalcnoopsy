# python3 photos.py FOLDER : hand.png (free photo of Burst, only the skin) and back.png (back of the iPhone 18 Pro, apple.com). Loaded fresh each time, never put into the project.
import io,sys,cv2,numpy as np,urllib.request
from PIL import Image,ImageDraw
from scipy import ndimage as nd
d=sys.argv[1]+'/';load=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read()
a=cv2.imdecode(np.frombuffer(load('https://burst.shopifycdn.com/photos/hand-holds-out-phone-against-black-background.jpg?width=4460'),np.uint8),1);assert a.shape[:2]==(2973,4460),('the photo has another size now: measure again',a.shape)
h,w=a.shape[:2];a=a[:,int(w*.15):int(w*.85)];a=cv2.resize(a,(3400//2*2,int(a.shape[0]*3400/a.shape[1])),interpolation=cv2.INTER_AREA)
sm=cv2.resize(a,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);f=sm.astype(float);B,G,R=f[...,0],f[...,1],f[...,2]
skin=(R-B>16)&(R>42);skin[int(sm.shape[0]*.82):]=False
lb,n=nd.label(nd.binary_closing(skin,iterations=3));sz=nd.sum(skin,lb,range(1,n+1));keep=np.isin(lb,1+np.where(sz>250)[0])
keep=nd.binary_fill_holes(keep)
m=np.full(sm.shape[:2],cv2.GC_BGD,np.uint8);m[nd.binary_dilation(keep,iterations=9)]=cv2.GC_PR_BGD;m[keep]=cv2.GC_PR_FGD;m[nd.binary_erosion(keep,iterations=5)]=cv2.GC_FGD
cv2.grabCut(sm,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
k=sm.shape[1]/1700;Y,X=np.mgrid[:sm.shape[0],:sm.shape[1]]/k
low=(cv2.GaussianBlur(R-B,(0,0),2)>5.5)&(cv2.GaussianBlur(R,(0,0),2)>27)&(X<850)&(Y>820)&(Y<1300);low=nd.binary_opening(nd.binary_closing(low,iterations=4),iterations=2)
fg=((m==1)|(m==3))|low;fg=nd.binary_fill_holes(nd.binary_closing(fg,iterations=5));lb,n=nd.label(fg);sz=nd.sum(fg,lb,range(1,n+1));fg=np.isin(lb,1+np.where(sz>300)[0]);print('parts',sorted(sz)[-6:])
al=cv2.resize(nd.gaussian_filter(nd.binary_erosion(fg,iterations=1).astype(np.float32),1.0),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC);al=np.clip((al-.25)/.6,0,1)
g=np.clip((a.astype(float)/255)**.86*255*1.04,0,255)
Image.fromarray(np.dstack([g[...,::-1],al*255]).astype('uint8')).resize((1700,round(1700*a.shape[0]/a.shape[1])*1)).save(d+'hand.png');print(Image.open(d+'hand.png').size)
b=Image.open(io.BytesIO(load('https://www.apple.com/v/iphone-18-pro/e/images/overview/product-viewer/loader__bjo96i52l46a_large_2x.jpg'))).convert('RGB');W,H=b.size;assert (W,H)==(464,954);b=b.resize((W*2,H*2),Image.LANCZOS)
k=Image.new('L',(W*4,H*4),0);ImageDraw.Draw(k).rounded_rectangle((16,4,W*4-17,H*4-5),radius=296,fill=255);b.putalpha(k.resize(b.size,Image.LANCZOS));b.save(d+'back.png');print('back',b.size)
