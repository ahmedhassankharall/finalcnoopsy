"""Old edge code against new edge code: both ears of saved moments, original | old | new, and how much changed.
python3 edge_compare.py OLDDIR NEWDIR OUT.jpg BASE name_t ..      OLDDIR / NEWDIR contain an edges.py; BASE contains ed/<name>_<t>.npz (edge_inputs.py) and p/<name>/bgplate.npz; MIN=60 shows only bigger changes"""
import sys,subprocess,importlib.util,time,numpy as np;from PIL import Image,ImageDraw;from pathlib import Path
S=sys.argv[4].rstrip('/')+'/'
def load(d,n):
    q=importlib.util.spec_from_file_location(n,d+'/edges.py');m=importlib.util.module_from_spec(q);q.loader.exec_module(m);return m
Eo,En=load(sys.argv[1],'eo'),load(sys.argv[2],'en');V=[]
for nm in sys.argv[5:]:
    d=nm.split('_')[0];z=np.load(S+f'ed/{nm}.npz');b=np.load(S+f'p/{d}/bgplate.npz') if Path(S+f'p/{d}/bgplate.npz').exists() else None;pl=(b['bg'].astype(np.float32)/255,b['ok']) if b is not None else None;im=z['img'].astype(np.float32)/255;ty=int(z['ty']);a0=z['a'].astype(np.float32);h=a0[ty+100:ty+400].sum(0);cx=int((h*np.arange(1080)).sum()/h.sum());o=[im]
    for E in(Eo,En):
        face={k[2:]:(z[k].astype(np.float32) if k!='f_box' else z[k]) for k in z.files if k.startswith('f_')};E._MEM.clear();t0=time.time();y,a=E.refine(im,a0,z['prob'].astype(np.float32),int(z['y0']),ty,face,pl,bool(z['key']));k=a[...,None];o.append(y*k+np.array([219,250,115])/255*(1-k));tt=time.time()-t0
    print(nm,'lines',{k:(v[0]-ty,v[1][::20].round().astype(int).tolist()) for k,v in En._MEM.items() if k.startswith('line')},'ears',(np.array(En._MEM['ears'][-1])).tolist(),'sure',En._MEM.get('sure'),f'{tt:.1f}s')
    for sg in(-1,1):
        x0=cx-250 if sg<0 else cx+110;row=[]
        for i,q in enumerate(o):
            v=Image.fromarray((q[ty+190:ty+510,x0:x0+140]*255).clip(0,255).astype(np.uint8)).resize((280,640),3);ImageDraw.Draw(v).text((5,3),(nm+(' L' if sg<0 else ' R')) if i==0 else('old' if i==1 else 'new'),fill='red');row.append(v)
        df=float(np.abs(o[1][ty+190:ty+510,x0:x0+140]-o[2][ty+190:ty+510,x0:x0+140]).max(2).sum());print('   ',nm,'L' if sg<0 else 'R',f'change {df:.0f}')
        if df>float(__import__('os').environ.get('MIN','0')):V.append(row)
n=len(V);O=Image.new('RGB',(n*3*282+n*10,640),'#d00')
for i,r in enumerate(V):
    for j,v in enumerate(r):O.paste(v,(i*(3*282+10)+j*282,0))
O.save(sys.argv[3],quality=92);print(O.size)
