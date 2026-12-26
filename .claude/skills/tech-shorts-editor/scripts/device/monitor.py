# python3 -I monitor.py FOLDER : real monitor (LG UltraGear evo 27GM950B, front photo of lg.com) -> FOLDER/monitor.png with an empty screen (51,168)-(1949,1239) of 2000 x 2000. Never put the photo into the project.
import io,sys,urllib.request
from PIL import Image
import numpy as np
from scipy import ndimage as nd
u='https://media.us.lg.com/transform/f16ab020-7929-4f6c-a0e6-839df9ca1ba7/Monitor_27GM950B-B_gallery_1-introaward_5000x5000?io=transform:fit,width:2000'
a=np.asarray(Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read())).convert('RGB')).astype(float)
assert a.shape[:2]==(2000,2000),'the photo changed: measure the screen again'
a[165:1243,48:1952]=5; fg=a.min(2)<236; lb,n=nd.label(fg); k=1+int(np.argmax(nd.sum(fg,lb,range(1,n+1)))); m=nd.binary_fill_holes(lb==k)
al=np.clip(nd.gaussian_filter(nd.binary_erosion(m,iterations=1).astype(float),.8)*1.15-.07,0,1)
Image.fromarray(np.dstack([a,al*255]).astype('uint8')).save(sys.argv[1]+'/monitor.png')
