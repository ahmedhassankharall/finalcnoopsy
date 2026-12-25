# grid.py DIR OUT x0 y0 w h zoom frame.. : recording (above) with the outline of the cut-out in red and a grid with recording coordinates, cut-out (below)
import subprocess, sys, numpy as np, cv2; from PIL import Image, ImageDraw
d,o=sys.argv[1:3]; x0,y0,w,h,z=map(int,sys.argv[3:8]); F=[int(v) for v in sys.argv[8:]]; V=[]
g=lambda f,p,c,i: np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',f'{(i-.5)/30:.4f}','-i',f,'-frames:v','1','-vsync','0','-vf',f'crop={w}:{h}:{x0}:{y0}','-f','rawvideo','-pix_fmt',p,'-'],capture_output=True).stdout,np.uint8).reshape(h,w,c)
for i in F:
    r=g(d+'/head.mp4','rgb24',3,i); a=g(d+'/matte_a.mp4','gray',1,i); f=g(d+'/matte_fg.mp4','rgb24',3,i).astype(np.float32); k=a.astype(np.float32)/255; c=(f*k+np.float32([202,242,62])*(1-k)).clip(0,255).astype(np.uint8)
    R=np.asarray(Image.fromarray(r).resize((w*z,h*z),Image.BICUBIC)).copy(); m=cv2.resize(a[...,0],(w*z,h*z),interpolation=cv2.INTER_LINEAR); cs,_=cv2.findContours((m>127).astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE); cv2.drawContours(R,cs,-1,(255,0,0),1)
    q=Image.new('RGB',(w*z,h*z*2+4),'red'); q.paste(Image.fromarray(R),(0,0)); q.paste(Image.fromarray(c).resize((w*z,h*z),Image.BICUBIC),(0,h*z+4)); D=ImageDraw.Draw(q)
    for x in range((x0//20+1)*20,x0+w,20): D.line([((x-x0)*z,0),((x-x0)*z,6 if x%100 else 14)],fill='blue'); D.text(((x-x0)*z+2,0),str(x),fill='blue')
    for y in range((y0//20+1)*20,y0+h,20): D.line([(0,(y-y0)*z),(6,(y-y0)*z)],fill='blue'); D.text((2,(y-y0)*z),str(y),fill='blue')
    D.text((w*z-60,h*z-14),f'frame {i}',fill='red'); V.append(q)
O=Image.new('RGB',(sum(v.width+6 for v in V),V[0].height),'red'); x=0
for v in V: O.paste(v,(x,0)); x+=v.width+6
O.save(o,quality=93); print(O.size)
