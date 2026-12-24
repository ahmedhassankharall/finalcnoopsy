# python3 present.py  (in a video folder): the speaker must be there in every frame of every scene that shows him
import sys,os,subprocess;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));sys.argv=['short.py']
import short as s,numpy as np
b=subprocess.run(['ffmpeg','-v','error','-i','matte_a.mp4','-vf','scale=54:72:flags=area','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout;A=np.frombuffer(b,np.uint8).reshape(-1,72,54).astype(np.float32)/255;area=A.reshape(len(A),-1).sum(1);F=s.Film();bad=[]
for i,sc in enumerate(F.sc):
    if sc.layout=='full':continue
    a,z=int(round(F.st[i]*30)),min(len(A),int(F.st[i+1]*30));q=area[a:z]
    if len(q) and q.min()<.55*np.median(area[area>50]):bad.append((i,round(F.st[i],2),float(q.min())))
print(os.path.basename(os.getcwd()),len(A),'frames, scenes with a missing speaker:',bad or 'none')
