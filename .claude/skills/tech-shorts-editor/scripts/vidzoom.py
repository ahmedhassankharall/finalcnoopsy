# vidzoom.py VIDEO OUT x y w h zoom cols frame.. : enlarged pieces of a finished video, numbered
import subprocess, sys, numpy as np; from PIL import Image, ImageDraw
v,o=sys.argv[1:3]; x,y,w,h,z,c=map(int,sys.argv[3:9]); V=[]
for i in map(int,sys.argv[9:]):
    b=subprocess.run(['ffmpeg','-v','error','-ss',f'{(i-.5)/30:.4f}','-i',v,'-frames:v','1','-vsync','0','-vf',f'crop={w}:{h}:{x}:{y}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; p=Image.fromarray(np.frombuffer(b,np.uint8).reshape(h,w,3)).resize((w*z,h*z),Image.BICUBIC); ImageDraw.Draw(p).text((4,4),f'{i}  {i/30:.2f} s',fill='yellow'); V.append(p)
O=Image.new('RGB',(c*(w*z+6),-(-len(V)//c)*(h*z+6)),'blue'); [O.paste(p,(k%c*(w*z+6),k//c*(h*z+6))) for k,p in enumerate(V)]; O.save(o,quality=90); print(O.size)
