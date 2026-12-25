# recgrid.py DIR OUT x0 y0 w h zoom cols frame.. : recorded frames with a coordinate grid (every 20 px)
import subprocess, sys, numpy as np; from PIL import Image, ImageDraw
d,o=sys.argv[1:3]; x0,y0,w,h,z,c=map(int,sys.argv[3:9]); V=[]
for i in map(int,sys.argv[9:]):
    b=subprocess.run(['ffmpeg','-v','error','-ss',f'{(i-.5)/30:.4f}','-i',d+'/head.mp4','-frames:v','1','-vsync','0','-vf',f'crop={w}:{h}:{x0}:{y0}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; v=Image.fromarray(np.frombuffer(b,np.uint8).reshape(h,w,3)).resize((w*z,h*z),Image.BICUBIC); D=ImageDraw.Draw(v)
    for x in range((x0//20+1)*20,x0+w,20): D.line([((x-x0)*z,0),((x-x0)*z,h*z)],fill=(0,90,255) if x%100==0 else (120,170,255),width=1); D.text(((x-x0)*z+2,1),str(x),fill='red')
    for y in range((y0//20+1)*20,y0+h,20): D.line([(0,(y-y0)*z),(w*z,(y-y0)*z)],fill=(0,90,255) if y%100==0 else (120,170,255),width=1); D.text((2,(y-y0)*z+1),str(y),fill='red')
    D.text((w*z-70,h*z-14),f'frame {i}',fill='red'); V.append(v)
O=Image.new('RGB',(c*(w*z+6),-(-len(V)//c)*(h*z+6))); [O.paste(v,(k%c*(w*z+6),k//c*(h*z+6))) for k,v in enumerate(V)]; O.save(o,quality=92); print(O.size)
