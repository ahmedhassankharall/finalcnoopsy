import json,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
S='/tmp/claude-0/s/400345259901/scratchpad/';W4=S+'web4/';I=S+'p/ios/a/';U=S+'p/oneui/a/'
def cut(src,dst,seeds,tol=6,er=2,crop=None):
    m=Image.open(src).convert('RGB');m=m.crop(crop) if crop else m;a=cv2.cvtColor(np.asarray(m),cv2.COLOR_RGB2BGR);H,W=a.shape[:2];k=np.zeros((H+2,W+2),np.uint8)
    for p in seeds:cv2.floodFill(a.copy(),k,(p[0]%W,p[1]%H),0,(tol,)*3,(tol,)*3,8|cv2.FLOODFILL_FIXED_RANGE|cv2.FLOODFILL_MASK_ONLY|(255<<8))
    f=(k[1:-1,1:-1]==0).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(f);f=(l==1+int(np.argmax(st[1:,4]))).astype(np.uint8);p=cv2.copyMakeBorder(f,0,8,0,0,cv2.BORDER_REPLICATE);p=cv2.erode(p,np.ones((3,3),np.uint8),iterations=er)[:H];al=cv2.GaussianBlur(p*255,(0,0),.9);x,y,w,h=cv2.boundingRect(p)
    r=Image.fromarray(np.dstack([np.asarray(m),al]),'RGBA').crop((x,max(0,y-1),x+w,H));r.save(dst);print(dst.split('/')[-1],r.size);return r
# iOS
cut(W4+'gb2/003.jpg',I+'up2731.png',[(5,5),(-5,5),(5,-30),(-5,-30)],8)
cut(W4+'apple/backup.png',I+'backup.png',[(380,14),(20,500),(-20,500),(20,1000),(-20,1000)],5)
for a,b in(('rog/pr4.webp','relay.png'),('rog/su0.webp','home.png'),('rog/su1.webp','settings.png'),('rog/su2.webp','general.png')):Image.open(W4+a).convert('RGB').save(I+b)
n=Image.open(W4+'ap_ios-26-iphone-17-pro-settings-general-software-update.png').convert('RGB');n.crop((44,716,598,905)).save(I+'updatenow.png')
for k in('16','17','18_pro'):Image.open(W4+f'ip/iphone_{k}.jpg').convert('RGB').save(I+f'ip{k[:2]}.jpg',quality=95)
j=json.load(open(W4+'apsec.json'));P=Image.open(W4+'apsec.png').convert('RGB');z=lambda b:[v*3 for v in b]
def piece(parts,name,hl):
    H=sum(b-a for a,b in parts);o=Image.new('RGB',(1116,H),'white');y=0;off=[]
    for a,b in parts:o.paste(P.crop((0,a,1116,b)),(0,y));off.append((a,b,y));y+=b-a
    o.save(I+name);r={}
    for k in hl:
        q=[]
        for x,t,w,h in j[k]:
            for a,b,yy in off:
                if a<=t*3<b:q.append([round(x*3-6),round(t*3-a+yy-6),round((x+w)*3+6),round((t+h)*3-a+yy+8)])
        r[k]=q
    print(name,o.size,json.dumps(r))
s=lambda k,p=0,q=0:(round(j[k][1]*3-p),round((j[k][1]+j[k][3])*3+q))
piece([s('mb_h',34,22),s('mb_i',16,34)],'mb.png',['hl_code','hl_attack']);piece([s('wk_h',34,22),s('wk_i',16,34)],'wk.png',['hl_ip']);piece([s('h1',40,26)],'sec.png',[]);piece([s('mb_i',34,34)],'mb2.png',['hl_code','hl_attack'])
a0=round(j['mb_a'][1]*3);piece([(a0-14,a0+68)],'av11.png',['mb_av'])
# One UI
m=Image.open(W4+'gh7/005.webp').convert('RGB');print('update',m.size);m.save(U+'update.png')
Image.open(W4+'gm3/017.jpg').convert('RGB').crop((1130,170,2470,2022)).resize((1005,1389),Image.LANCZOS).save(U+'qp.jpg',quality=95)
Image.open(W4+'gm4/017.jpg').convert('RGB').crop((455,0,2075,1440)).resize((1215,1080),Image.LANCZOS).save(U+'qpedit.jpg',quality=95)
Image.open(W4+'gl1/086.png').convert('RGB').save(U+'lock.png');Image.open(W4+'gl1/072.png').convert('RGB').save(U+'clock.png')
Image.open(W4+'gh3/016.jpg').convert('RGB').crop((236,284,1016,1820)).save(U+'tape.png');Image.open(W4+'gh3/010.jpg').convert('RGB').crop((236,708,1017,1782)).save(U+'pens.png')
Image.open(W4+'gh1/000.jpg').convert('RGB').save(U+'members.png');Image.open(W4+'gh1/001.jpg').convert('RGB').save(U+'swupdate.png');Image.open(W4+'bk/s2.png').convert('RGBA').save(U+'cloud.png')
# overview with pixel grid
L=[I+'up2731.png',I+'backup.png',I+'relay.png',I+'home.png',I+'settings.png',I+'general.png',I+'updatenow.png',U+'update.png',U+'qp.jpg',U+'qpedit.jpg',U+'tape.png',U+'pens.png',U+'members.png',U+'swupdate.png']
o=Image.new('RGB',(7*420,2*930),'#5a6a5a');d=ImageDraw.Draw(o)
for i,f in enumerate(L):
    m=Image.open(f).convert('RGBA');W,H=m.size;q=ImageDraw.Draw(m)
    for v in range(0,H,200):q.line((0,v,W,v),fill=(255,0,0,255),width=max(1,W//500));q.text((4,v),str(v),fill=(255,0,0,255),font_size=max(12,W//28))
    m.thumbnail((410,900));o.paste(m,(i%7*420+5,i//7*930+22),m);d.text((i%7*420+5,i//7*930+4),f.split('/')[-1]+f' {W}x{H}',fill='yellow')
o.save(S+'cg/grid.jpg',quality=90)
