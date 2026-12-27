# after duo_test.cjs: a line on the fold (0-255, good under 4 on an even background) and the biggest jump of brightness between two frames
import glob,numpy as np
from PIL import Image
W=[];R=[]
for f in sorted(glob.glob('foldtest/*.png')):
    x,y=map(float,f[:-4].split('_')[1:]);X=int(x);y=int(y);a=np.asarray(Image.open(f).convert('L')).astype(float)[y+6:y+40,X-16:X+17].mean(0);W.append(float(np.max(np.minimum(np.abs(a[1:-1]-a[:-2]),np.abs(a[1:-1]-a[2:]))[4:-4])));R.append(a[[6,26]])
print(len(W),'frames, line at the fold:',np.round(W[::4],1),'biggest jump:',np.abs(np.diff(np.array(R),axis=0)).max().round(1))
