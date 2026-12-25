# rcorner.py VIDEO OUT x0 y0 w h zoom t0 n step MOD.. : recording, then the cut-out of every module folder (from stored model results), on the wall colour, with the colour tone of the video
import sys,importlib.util,pickle,zlib,glob,subprocess,json,os,numpy as np;from PIL import Image,ImageDraw
S='/tmp/claude-0/s/400345259901/scratchpad/';d,out=sys.argv[1:3];x0,y0_,w_,h_,zo=map(int,sys.argv[3:8]);t0=float(sys.argv[8]);n,st=int(sys.argv[9]),int(sys.argv[10]);M=sys.argv[11:]
z=np.load(S+f'p/{d}/bgplate.npz');pl=(z['bg'].astype(np.float32)/255,z['ok']);key=json.load(open(S+f'p/{d}/matte.json')).get('key',1);cd=max(glob.glob(S+f'p/{d}/cut_cache/*/'),key=os.path.getmtime)
f0=round(t0*30);w=min(10,f0);Fr=[]
p=subprocess.Popen(['ffmpeg','-v','quiet','-ss',f'{(f0-w)/30-.005 if f0>w else 0:.3f}','-i',S+f'p/{d}/head.mp4','-frames:v',str(w+n*st),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
for i in range(f0-w,f0+n*st): Fr.append((i,p.stdout.read(1080*1440*3)))
R=[]
for m in M:
    q=importlib.util.spec_from_file_location('en',m+'/edges.py');E=importlib.util.module_from_spec(q);q.loader.exec_module(E);row=[];org=[]
    for i,b in Fr:
        try:a,pr,y0,raw,ty,cx=pickle.loads(zlib.decompress(open(cd+f'{i:05d}','rb').read()))
        except FileNotFoundError:continue
        x=np.frombuffer(b,np.uint8).reshape(1440,1080,3).astype(np.float32)/255;face,_=E.parse(None,x,ty,cx,raw=raw);y,al=E.refine(x,a.astype(np.float32)/255,pr.astype(np.float32)/255,y0,ty,face,pl,key=key)
        if i<f0 or (i-f0)%st:continue
        s=(slice(y0_,y0_+h_),slice(x0,x0+w_));k=al[...,None][s];c=y[s]*k+np.array([52,62,42])/255*(1-k);row.append(c);org.append((i,x[s]))
    if not R:R.append([v for _,v in org]);T=[i for i,_ in org]
    R.append(row)
O=Image.new('RGB',(len(T)*(w_*zo+4),len(R)*(h_*zo+4)),'red')
for r,row in enumerate(R):
    for k,v in enumerate(row):
        im=Image.fromarray((v*255).clip(0,255).astype(np.uint8)).resize((w_*zo,h_*zo),Image.LANCZOS)
        if not r:ImageDraw.Draw(im).text((3,2),f'{T[k]/30:.2f}',fill='red')
        O.paste(im,(k*(w_*zo+4),r*(h_*zo+4)))
O.save(out,quality=92);print(O.size)
