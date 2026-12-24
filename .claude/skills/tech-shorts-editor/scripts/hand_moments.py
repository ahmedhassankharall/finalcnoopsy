# moments with the most skin in the lower part of the picture (hands), one per 6 s; prints times
import subprocess,numpy as np,sys
b=subprocess.run(['ffmpeg','-v','error','-threads','2','-i','head.mp4','-vf','fps=3,scale=108:144','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout;x=np.frombuffer(b,np.uint8).reshape(-1,144,108,3).astype(int)
r,g,bl=x[...,0],x[...,1],x[...,2];sk=(r>95)&(r-g>18)&(r-bl>35)&(g>bl-5);m=sk[:,84:128].reshape(len(x),-1).mean(1);o=[]
for i in range(0,len(m),18):
    j=i+int(np.argmax(m[i:i+18]))
    if m[j]>.05:o.append((round(float(m[j]),2),round(j/3+.02,2)))
print(sys.argv[1],sorted(o,reverse=True)[:8])
