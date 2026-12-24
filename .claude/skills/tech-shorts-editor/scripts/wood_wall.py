"""Studio wall of real-looking wooden slats (slat wall / fluted wood panel) with a lime light tube. Everything is calculated: slats with rounded edges and visible sides (camera in the middle),
wood grain, dark felt in the gaps, a soft lamp behind the head, the light of the tube on the edges of the slats.
In a video: PLATE = dict(kind="wood_honey") in scenes.py; kinds: wood_honey (light wood, thin grey gaps, daylight: the user's own reference picture, 24 December 2026), wood_honey_angled (seen from the side),
wood_honey_lime (with our lime light), wood_walnut, wood_oak (wide black gaps, lime light).
python3 wood_wall.py OUT.jpg W H KIND      a picture of its own in any size (2160 3840 or 3840 2160 for 4K)"""
import sys,numpy as np,cv2
lin=lambda c:np.where(np.array(c)/255<=.04045,np.array(c)/255/12.92,((np.array(c)/255+.055)/1.055)**2.4).astype(np.float32)
hx=lambda s:[int(s[i:i+2],16) for i in(1,3,5)]
TONES=dict(walnut=("#2A170D","#6B4327","#8C5E3A"),oak=("#7A5733","#B98C5B","#D3AC7A"),black=("#0D0C0B","#24211E","#37322D"),honey=("#AC7C4A","#D0A370","#E0BA8A"))
def noise(rng,h,w,sy,sx):
    a=rng.normal(0,1,(int(h/sy)+4,int(w/sx)+4)).astype(np.float32);M=np.float32([[sx,0,-sx*(1+rng.random())],[0,sy,-sy*(1+rng.random())]]);return cv2.warpAffine(a,M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def grain(rng,h,w,k):
    """0..1 darkness of the wood of one slat; k = pixels per mm"""
    x=np.arange(w,dtype=np.float32)[None]/k;y=np.arange(h,dtype=np.float32)[:,None]/k;wave=noise(rng,h,1,420*k,1)*2.2+noise(rng,h,1,150*k,1)*.7;xs=x+wave
    if rng.random()<.45:                                     # cathedral grain: long arches
        n=rng.integers(1,3);v=np.full((h,w),1e9,np.float32)
        for _ in range(n):
            yc=rng.uniform(-300,h/k+300);xc=rng.uniform(4,w/k-4);v=np.minimum(v,np.sqrt((xs-xc)**2+((y-yc)/rng.uniform(38,60))**2))
        v=v+noise(rng,h,w,90*k,5*k)*.35;lam=rng.uniform(2.6,3.8)
    else: v=xs*rng.uniform(.75,1.0)+noise(rng,h,w,260*k,7*k)*.9+noise(rng,h,w,90*k,3*k)*.25+rng.uniform(0,9);lam=rng.uniform(2.2,3.4)
    t=(v/lam)%1;ring=np.clip(t*1.15,0,1)**2.2*(1-np.clip((t-.90)/.10,0,1))                 # soft early wood, dark sharp late wood
    f=noise(rng,h,w,70*k,.9*k)*.10+noise(rng,h,w,28*k,.45*k)*.075+noise(rng,h,w,300*k,9*k)*.10
    p=noise(rng,h,w,9*k,.30*k);pores=np.clip((p-1.25)/.9,0,1)*.55*(.45+.55*ring)
    return np.clip(.30+.36*ring+f,0,1)+pores
def wall(W,H,mm,tone="walnut",tube=.90,tube_y=(60,1100),lamp=(.5,470),seed=11,period=44.,slat=30.,depth=20.,cam=2300.,ss=1,key=1.0,lime="#CAF23E",felt_c=(15,15,14),felt_l=.18,contrast=1.0,day=0.,camx=0.,light=1.0):
    k=W/mm;rng=np.random.default_rng(seed);X=(np.arange(W,dtype=np.float32)+.5)/k-mm/2;Y=((np.arange(H,dtype=np.float32)+.5)/k)[:,None];n=int(mm/period)+4;off=-(n//2)*period-slat/2+period*.5*0
    i=np.floor((X-off)/period).astype(int);u=X-off-i*period;front=u<slat;gx=u-slat;gap=period-slat                                        # u = mm from the left edge of the slat
    Xc=X-camx;e=np.where(Xc>0,gap-gx,gx);t=np.where(front,0,e*cam/np.maximum(np.abs(Xc),1));side=~front&(t<depth);felt=~front&~side;who=np.where(front,i,np.where(Xc>0,i+1,i))        # which slat's side is seen in the gap
    d1,d2,d3=(lin(hx(c)) for c in TONES[tone]);alb=np.zeros((H,W,3),np.float32)
    for s in np.unique(who):
        c=np.where(who==s)[0]
        if not len(c):continue
        w_=int(np.ceil(slat*k))+2;r=np.random.default_rng(seed*1000+int(s));g=grain(r,H,w_,k);col=np.where(front[c],np.clip((u[c]*k).astype(int),0,w_-1),np.where(Xc[c]>0,0,w_-1));m=np.clip((g[:,col]-.42)*contrast+.42,0,1.3);tint=1+r.normal(0,.10*min(1,contrast+.15));warm=r.normal(0,.03)
        q=m[...,None];a=np.where(q<.5,d3*(1-q*2)+d2*(q*2),d2*(1-np.clip(q*2-1,0,1))+d1*np.clip(q*2-1,0,1));alb[:,c]=a*tint*np.array([1+warm,1,1-warm],np.float32)
    if felt.any(): alb[:,felt]=lin(felt_c)*(1+.10*noise(rng,H,int(felt.sum()),1.6*k,1.2*k)+.05*noise(rng,H,int(felt.sum()),40*k,3*k))[...,None]
    r=2.0;nx=np.zeros(W,np.float32);nx=np.where(front&(u<r),-(1-u/r),nx);nx=np.where(front&(slat-u<r),1-(slat-u)/r,nx);nx=nx*.85;nx=np.where(side,np.where(Xc>0,-1,1),nx).astype(np.float32);nz=np.sqrt(np.clip(1-nx**2,0,1));z=np.where(front,0,-np.minimum(t,depth))
    # lamp in front of the wall (soft, slightly from the left and above) and room light
    lx=((lamp[0]-.5)*mm-X)/900.;ln=np.sqrt(lx**2+1);lam=np.clip((nx*lx+nz)/ln,0,1);occ=np.where(front,1,np.where(side,np.exp(-t/9)*.75,felt_l if day else .16)).astype(np.float32);edge=np.where(front,np.exp(-((np.minimum(u,slat-u)-1.1)/.75)**2)*np.clip(nx*np.sign(lx)*1.6+.25,0,1),0).astype(np.float32)          # satin varnish: a thin light line on the edges that face the lamp
    spot=.055+key*(.85*np.exp(-((X-(lamp[0]-.5)*mm)/(.46*mm))**2-((Y-lamp[1])/(620))**2)+.16*np.exp(-Y/700));E=(1-day)*(spot*(lam*occ)[None]+.030*occ[None])+day*(light*(.60+.07*(Y/(H/k))-.05*(X/mm))*((.35+.65*lam)*np.where(side,np.exp(-t/14)*.62,occ))[None]);E=E.astype(np.float32);rgb=alb*(E[...,None]*np.array([1.0,.94,.84],np.float32))+(spot*edge[None])[...,None]*np.array([.075,.066,.054],np.float32)
    # lime tube, 34 mm in front of the slats
    xt=(tube-.5)*mm;zt=34.;vx=xt-X;vz=zt-z;rho=np.sqrt(vx**2+vz**2);cosn=np.clip((nx*vx+nz*vz)/rho,0,1);y0,y1=tube_y;f=((y1-Y)/np.sqrt((y1-Y)**2+rho**2)+(Y-y0)/np.sqrt((Y-y0)**2+rho**2))/2
    lit=np.where(front,1,np.clip(1.4-np.maximum(t,0)/np.maximum(gap*zt/np.maximum(np.abs(vx),1),.8),0,1)).astype(np.float32);G=(np.clip(f,0,1)*(cosn*lit/np.maximum(rho,20)*30)[None]).astype(np.float32);C=lin(hx(lime));far=(.10*np.exp(-(vx/210)**2)[None]*np.exp(-(np.maximum(0,np.abs(Y-(y0+y1)/2)-(y1-y0)/2+60)/190)**2)*occ[None]).astype(np.float32);rgb+=(alb*.9+.012)*((G*1.9+far)[...,None]*C)*float(tube_y[1]>tube_y[0])
    # the tube itself, with its glow
    d=np.abs(X-xt);on=np.clip((Y-y0)*k/2,0,1)*np.clip((y1-Y)*k/2,0,1);core=(np.clip((7.2-d)*k/1.5+.5,0,1))[None]*on;prof=(1-.35*np.clip(d/7.2,0,1)**2)[None];tubec=np.array([.93,1.0,.52],np.float32);rgb=rgb*(1-core[...,None])+core[...,None]*prof[...,None]*tubec*1.25
    cap=(np.clip((8.4-d)*k/1.5+.5,0,1))[None]*(np.clip((Y-(y0-16))*k/2,0,1)*np.clip((y0-Y)*k/2,0,1)+np.clip((Y-y1)*k/2,0,1)*np.clip((y1+16-Y)*k/2,0,1));cap=cap*float(tube_y[1]>tube_y[0]);rgb=rgb*(1-cap[...,None])+cap[...,None]*lin([26,27,24])
    q=8;sm=cv2.resize((core*prof).astype(np.float32),(W//q,H//q),interpolation=cv2.INTER_AREA);bl=sum(a*cv2.GaussianBlur(sm,(0,0),s*k/q) for a,s in((.55,9),(.55,34),(.70,110)));bl=cv2.resize(bl,(W,H),interpolation=cv2.INTER_CUBIC);rgb+=(tubeon:=float(tube_y[1]>tube_y[0]))*np.clip(bl,0,None)[...,None]*C*.34
    vig=1-(.42*(1-day)+.16*day)*((X/(mm*.62))**2+((Y-H/k*.40)/(H/k*.80))**2);rgb*=np.clip(vig,.30,1)[...,None]
    x=rgb*1.55;x=x*(1+x/6.0)/(1+x);x=np.clip(x,0,1);o=np.where(x<=.0031308,x*12.92,1.055*x**(1/2.4)-.055)*255;o=cv2.GaussianBlur(o.astype(np.float32),(0,0),max(.6,.35*k));o+=np.random.default_rng(1).normal(0,.7,o.shape[:2])[...,None]
    return o.clip(0,255).round().astype(np.uint8)
def angled(tex,W,H,yaw=30,fov=52,shift=0.):
    """the flat wall seen from the side, like a real room: vertical lines stay vertical, the strips get narrower with the distance"""
    h,w=tex.shape[:2];f=W/2/np.tan(np.radians(fov/2));th=np.radians(yaw);P=[]
    d=1.0;sc=w/2.6                                                                                # texture pixels per wall unit
    for x,y in((0,0),(W,0),(W,H),(0,H)):
        a,b=(x-W/2)/f,(y-H/2)/f;den=np.cos(th)-a*np.sin(th);tt=d/den;P.append([w*(.5+shift)+(tt*(a*np.cos(th)+np.sin(th))-np.tan(th))*sc,h/2+tt*b*sc])
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[W*2,0],[W*2,H*2],[0,H*2]]),np.float32(P));o=cv2.warpPerspective(tex,M,(W*2,H*2),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT);return cv2.resize(o,(W,H),interpolation=cv2.INTER_AREA)
def room(W,H,yaw=32,fov=36,unit=1000.,q=3.0,**k):
    """the same wall seen from the side in any size: only the piece of wall that is really seen is calculated"""
    f=W/2/np.tan(np.radians(fov/2));th=np.radians(yaw);C_=[]
    for x,y in((0,0),(W,0),(W,H),(0,H)): a,b=(x-W/2)/f,(y-H/2)/f;tt=1/(np.cos(th)-a*np.sin(th));C_.append(((tt*(a*np.cos(th)+np.sin(th))-np.tan(th))*unit,tt*b*unit))
    C_=np.array(C_);xa,xb=C_[:,0].min()-10,C_[:,0].max()+10;yb=np.abs(C_[:,1]).max()+10;t=wall(int((xb-xa)*q),int(2*yb*q),xb-xa,camx=-np.tan(th)*unit-(xa+xb)/2,cam=unit,**k);P=np.stack([(C_[:,0]-xa)*q,(C_[:,1]+yb)*q],1)
    z=2 if W<1500 else 1.5;M=cv2.getPerspectiveTransform(np.float32([[0,0],[W*z,0],[W*z,H*z],[0,H*z]]),np.float32(P));o=cv2.warpPerspective(t,M,(int(W*z),int(H*z)),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT);return cv2.resize(o,(W,H),interpolation=cv2.INTER_AREA)
HONEY=dict(tone="honey",period=40.,slat=30.,depth=12.,felt_c=(168,167,156),felt_l=.60,contrast=.62)
def make(kind,W,H,sharp=True):
    """wall of one kind in any size; the strips keep their real size: about one metre of wall in an upright picture, 1.7 m in a wide one"""
    up=H>=W;mm=960. if up else 1720.;h=H/W*mm;T=dict(tube=.90,tube_y=(h*.035,h*.60),lamp=(.47,h*.27)) if up else dict(tube=.88,tube_y=(h*.06,h*.70),lamp=(.47,h*.36));k=kind.replace("wood_","")
    if W<1200 and up: mm=860.;h=H/W*mm;T=dict(tube=.90,tube_y=(h*.05,h*.64),lamp=(.47,h*.30))          # window of a video: a little closer
    if k=="honey": return wall(W,H,mm,tube_y=(0,-1),day=1.,**HONEY)
    if k=="honey_angled": return room(W,H,fov=(50 if W<1200 else 36) if up else 58,q=3.0 if up else 2.6,tube_y=(0,-1),day=1.,**HONEY)
    if k=="honey_lime": return wall(W,H,mm,key=.95,**T,**HONEY)
    return wall(W,H,mm,k,key=.62 if k=="oak" else 1.0,**T)
if __name__=='__main__':
    cv2.imwrite(sys.argv[1],make(sys.argv[4],int(sys.argv[2]),int(sys.argv[3]))[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,97])
