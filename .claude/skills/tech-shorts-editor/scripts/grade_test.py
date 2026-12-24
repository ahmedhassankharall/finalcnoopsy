"""Colour grade test for the speaker: one frame per video, before / after (paths at the top are from the session it was made in).\nparams(): black point per channel from the hair, white from the shirt, skin brightness 0.455, skin colour (R-B) 0.255. apply(): the grade."""
import sys,os;sys.path.insert(0,'/home/user/finalcnoopsy/.claude/skills/tech-shorts-editor/scripts')
S='/tmp/claude-0/s/400345259901/scratchpad/';os.environ['RVM_MODEL']=S+'job/m/rvm.onnx';os.environ['PERSON_MODEL']=S+'job/m/mc.tflite'
import short as s,numpy as np,json
s.MODEL=os.environ['RVM_MODEL']
from PIL import Image,ImageDraw,ImageEnhance
from ai_edge_litert.interpreter import Interpreter
it=Interpreter(os.environ['PERSON_MODEL'],num_threads=2);it.allocate_tensors();ii,oo=it.get_input_details()[0]['index'],it.get_output_details()[0]['index']
ses=s.session(3);W3=np.array([.299,.587,.114],np.float32)
def classes(im,ty):
    y0=int(min(max(0,ty-100),360));it.set_tensor(ii,(np.asarray(im.crop((0,y0,1080,y0+1080)).resize((256,256),2),np.float32)/255)[None]);it.invoke();c=it.get_tensor(oo)[0].argmax(-1)
    m=np.zeros((1440,1080),np.uint8);m[y0:y0+1080]=np.asarray(Image.fromarray(c.astype(np.uint8)).resize((1080,1080),0));return m
def params(x,c):
    hair,skin=x[c==1],x[c==3]
    lo=np.percentile(hair,4,axis=0);hi=np.percentile(x[c>0]@W3,99.7);hi=max(hi,.80)
    y=np.clip((skin-lo*.93)/(hi-lo*.93),1e-4,1)
    med=np.median(y,axis=0);l=float(np.median(y@W3));g=np.log(.455)/np.log(l)
    t=np.clip(med,1e-3,1)**g; tgt=np.array([.625,.435,.335]);gain=1+(tgt/t/(tgt/t).mean()-1)*.45
    d=dict(lo=(lo*.93).tolist(),hi=float(hi),g=float(np.clip(g,.7,2.2)),gain=gain.tolist(),sat=1.0)
    m=np.median(apply(skin[None],d)[0],axis=0);d['sat']=float(np.clip(.255/max(.05,m[0]-m[2]),.5,1.2));return d
def apply(x,p,k=None):
    sat=p.get('sat',1.0);k=.018 if p['g']<1 else .028
    y=np.clip((x-np.array(p['lo']))/(p['hi']-np.array(p['lo'])),0,1)**p['g']*np.array(p['gain'],np.float32);y=np.clip(y,0,1);y=y-k*np.sin(2*np.pi*y)
    l=(y@W3)[...,None];return np.clip(l+(y-l)*sat,0,1)
if __name__=='__main__':
    out={};names=sys.argv[1:];rows=[]
    for n in names:
        im=Image.open(n+'.png').convert('RGB');b=im.tobytes();r=s.ZERO
        for _ in range(6):f,p,r=s.rvm(ses,b,r)
        a=(p[0,0]*255).round().astype(np.uint8);ty,cx=s.measure(a);fg=np.clip(f[0].transpose(1,2,0),0,1);x=fg;c=classes(im,ty);q=params(np.asarray(im,np.float32)/255,c);out[n]=q
        print(n,'top',ty,{k:np.round(v,3).tolist() if not isinstance(v,float) else round(v,3) for k,v in q.items()})
        old=np.clip(((x+.02-.5)*1.06+.5),0,1)**(1/1.10)**1 ; old=np.clip(old,0,1)**(1/(1.14 if n in('v80','v80fe','reno','new') else 1.04))
        for z,tag in((old,'PEHLE'),(apply(x,q),'AB')):
            m=Image.fromarray((z*255).round().astype(np.uint8));m.putalpha(s.tidy(Image.fromarray(a)))
            c2=cx
            if tag=='AB':m=m.transpose(Image.FLIP_LEFT_RIGHT);c2=1080-cx
            cv=s.bg('dark').copy();s.stage(cv,(m,ty,c2),s.plate('slats','#34392F','#10120D',.90));v=cv.convert('RGB').crop((40,790,1040,1890)).resize((500,550),3);d=ImageDraw.Draw(v);d.rounded_rectangle((14,12,150,58),14,fill=s.LIME if tag=='AB' else '#222222');d.text((82,35),tag,font=s.C.font('bold',28),fill='#111111' if tag=='AB' else 'white',anchor='mm');rows.append(v)
    json.dump(out,open('grade.json','w'))
    k=len(names);cols=3;R=(k+cols-1)//cols;o=Image.new('RGB',(cols*1030+20,R*610+20),'#1a1a1a');d=ImageDraw.Draw(o)
    T=dict(ios='iOS 27.3.1',v80fe='V80 FE',reno='Reno 17',v80='V80',red='RedMagic 12 Pro',honor='Honor Magic 9',moto='Edge 70 Neo',oneui='One UI 9',new='Nayi video')
    for i,n in enumerate(names):
        X,Y=20+i%cols*1030,20+i//cols*610;o.paste(rows[2*i],(X,Y));o.paste(rows[2*i+1],(X+505,Y));d.text((X+6,Y+552),T[n],font=s.C.font('bold',30),fill='white')
    o.save('grade.jpg',quality=92)
