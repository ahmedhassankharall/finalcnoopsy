# python3 voice_env.py voice.wav > env.js : loudness of the voice, 30 values per second (mouth of the stand-in presenter)
import sys,json,numpy as np,soundfile as sf
from scipy import ndimage as nd
o,sr=sf.read(sys.argv[1]);o=o if o.ndim==1 else o.mean(1);h=sr//30;e=np.array([np.sqrt((o[i*h:(i+1)*h]**2).mean()) for i in range(int(len(o)/sr*30))]);e=e/np.percentile(e[e>1e-4],92)
print('const ENV='+json.dumps([round(float(min(1,x)),2) for x in nd.gaussian_filter1d(e,.7)])+';')
