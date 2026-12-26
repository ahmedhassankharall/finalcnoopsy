const END=38.6;
const CAPS=[[.1,2.0,'Mac ki *4 settings* foran badlein'],[2.1,4.2,'*MacBook* wale zaroor dekhein'],
[4.3,6.0,'#1 Trackpad *zor se* dabate hain?'],[6.1,7.3,'*Trackpad* kholein'],[7.4,8.8,'*Tap to click* on karein'],[8.9,11.0,'Ab sirf *halka sa touch*'],
[11.1,12.4,'#2 Screen *bari* karein'],[12.5,13.6,'*Desktop & Dock* mein'],[13.7,15.2,'Dock *auto hide* on'],[15.3,17.4,'Mouse neeche, *Dock hazir!*'],
[17.5,19.0,'#3 *Hot Corners* ka jadoo'],[19.1,20.4,'*Hot Corners* par click'],[20.5,22.5,'Ek corner: *Lock Screen*'],[22.6,25.3,'Mouse corner mein, *Mac lock!*'],
[25.4,27.0,'#4 Battery *kitni* bachi hai?'],[27.1,28.2,'*Menu Bar* kholein'],[28.3,29.4,'*Battery Options*'],[29.5,30.8,'Percentage *ON* karein'],[30.9,33.1,'Ab hamesha *samne* rahegi'],
[33.2,35.8,'Save karein, *Mac wale dost* ko bhejein']];
const el=id=>win.querySelector(`[data-id="${id}"]`);const off=(e,fx=.5,sc=0)=>{if(typeof e=='string')e=el(e);let x=0,y=0,n=e;while(n&&n!==scr){x+=n.offsetLeft;y+=n.offsetTop;n=n.offsetParent}return[x+e.offsetWidth*fx,y+e.offsetHeight/2-sc]};
const sT=sl.offsetHeight+92-590,ddH=PG['Desktop & Dock'].querySelector('.bd').offsetHeight+52-590;
const sbS=t=>sT*(P(t,5.0,5.6)-P(t,11.4,12.0));
const PGS=[['Appearance',0],['Trackpad',6.15],['Desktop & Dock',12.55],['Menu Bar',27.1]];
const CL=[[2.6,30,14],[3.45,...off(am.querySelector('.sso'),.4)],[6.05,...off(SR['Trackpad'],.5,sT)],[7.95,...off('TAP')],[12.45,...off(SR['Desktop & Dock'],.6)],[14.2,...off('HID')],[19.6,...off('HC',.5,ddH)],[20.7,...off('q3',.6)],[21.6,...off(hm.children[8],.45)],[22.3,...off('HD')],[27.0,...off(SR['Menu Bar'],.5)],[28.75,...off('BO')],[29.95,...off('PCT')],[30.7,...off('BD')]];
// ways of the pointer without a click
const WAY=[[8.0,8.5,640,560],[14.35,15.2,560,520],[15.4,15.95,600,744],[16.7,17.2,640,470],[17.6,17.9,760,420],[22.45,23.3,5,745],[25.6,26.2,420,420],[30.85,31.6,760,240]];
const FA=[600,392,.82],Z=1.625,X=600;const CAM=[[0,...FA],[2.0,...FA],[2.45,345,300,1.5],[3.5,345,300,1.5],[4.1,X,360,Z],[8.3,X,360,Z],[8.8,600,440,1.35],[10.8,600,440,1.35],[11.3,X,360,Z],[14.4,X,360,Z],[15.0,600,500,1.32],[17.1,600,500,1.32],[17.6,X,360,Z],[22.4,X,360,Z],[22.9,430,470,1.2],[23.5,430,470,1.2],[24.0,...FA],[25.1,...FA],[25.7,X,360,Z],[30.7,X,360,Z],[31.4,880,250,1.75],[32.9,880,250,1.75],[33.5,...FA],[99,...FA]];
const kf=(L,t)=>{let i=0;while(i<L.length-2&&t>L[i+1][0])i++;const a=L[i],b=L[i+1],k=io(cl((t-a[0])/(b[0]-a[0])));return a.slice(1).map((v,j)=>j==2?Math.exp(mix(Math.log(v),Math.log(b[j+1]),k)):mix(v,b[j+1],k))};
const hx=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16)),mc=(a,b,k)=>{a=hx(a);b=hx(b);return`rgb(${a.map((v,i)=>Math.round(mix(v,b[i],k)))})`};
const cap=document.getElementById('cap');let cur=-1;const on=(e,k,sc)=>{e.style.opacity=k;e.style.display=k<.004?'none':'';if(sc!==undefined)e.style.transform=`scale(${mix(sc,1,k)})`};const TG={TAP:8.0,HID:14.25,PCT:30.0};
// path of the pointer: list of [arrive, x, y, leave-after]
const PT=[[0,820,470],...CL.map(c=>[c[0]-.06,c[1],c[2],.6]),...WAY.map(w=>[w[1],w[2],w[3],w[1]-w[0]])].sort((a,b)=>a[0]-b[0]);
const pos=t=>{let i=0;while(i<PT.length-1&&t>=PT[i+1][0])i++;const a=PT[i],b=PT[i+1];if(!b)return[a[1],a[2]];const d=Math.min(b[3],(b[0]-a[0])*.85),k=P(t,b[0]-d,b[0]);return[mix(a[1],b[1],k),mix(a[2],b[2],k)-14*Math.sin(3.14*k)*(b[2]<730)]};
window.draw=t=>{
 const [cx,cy,z]=kf(CAM,t);cam.style.transform=`translate(${540-cx*z}px,${772-cy*z}px) scale(${z})`;
 on(am,P(t,2.65,2.75)*(1-P(t,3.6,3.75)));am.querySelector('.sso').style.cssText=t>3.2?'background:#2f6ff0;color:#fff':'';
 const w=P(t,3.65,4.05,out);on(win,cl(w));win.style.transform=`scale(${mix(.86,1,w)})`;mb.querySelector('.an').textContent=t>3.7?'System Settings':'Finder';mb.querySelector('.mt').style.left=t>3.7?'180px':'112px';mb.querySelector('.mt').textContent=t>3.7?'File Edit View Window Help':'File Edit View Go Window Help';dk.querySelector('.dts').style.opacity=t>3.7?1:0;
 sl.style.transform=`translateY(${-sbS(t)}px)`;let pi=0;PGS.forEach((p,i)=>{if(t>=p[1])pi=i});for(const q in PG)PG[q].style.display=q==PGS[pi][0]?'block':'none';for(const q in SR){const a=q==PGS[pi][0];SR[q].style.background=a?'#2f6ff0':'';SR[q].style.color=a?'#fff':''}
 const D=PG['Desktop & Dock'].querySelector('.bd');D.style.transform=`translateY(${-ddH*P(t,18.0,18.9)}px)`;
 win.querySelectorAll('.tg').forEach(e=>{const T=TG[e.dataset.id],k=T?P(t,T,T+.18):+e.dataset.on;e.style.background=mc('#d6d7dc','#2f6ff0',k);e.firstChild.style.left=mix(2,13,k)+'px'});
 // sheets
 const h=P(t,19.65,19.95,out)*(1-P(t,22.35,22.55)),b=P(t,28.8,29.1,out)*(1-P(t,30.75,30.95));on(hc,h,.92);on(bo,b,.92);on(shd,Math.max(h,b));on(hm,P(t,20.75,20.85)*(1-P(t,21.7,21.85)));[...hm.children].forEach((e,i)=>{const s=i==8&&t>21.25;e.style.background=s?'#2f6ff0':'';e.style.color=s?'#fff':''});el('q3').firstChild.textContent=t>21.7?'Lock Screen':'–';el('HC').style.background=t>19.6&&t<19.8?'#cfcfd5':'';el('BO').style.background=t>28.75&&t<28.95?'#cfcfd5':'';
 // dock hides itself, comes back with the pointer
 const dh=P(t,14.75,15.15)-P(t,15.95,16.25,out)+P(t,17.1,17.5);dk.style.transform=`translateY(${90*dh}px)`;
 on(lk,P(t,23.3,23.55)*(1-P(t,25.2,25.5)));
 const pc=P(t,30.05,30.3);mb.querySelector('.pc').style.opacity=pc;mb.querySelector('.pc').style.cssText+=t>31.5&&t<33.2?`;background:#CAF23E;color:#12140d;border-radius:7px;line-height:20px;top:4px;padding:0 5px;text-shadow:none`:';background:none;color:#fff;line-height:28px;top:0;padding:0';
 // trackpad card
 const c=P(t,8.6,9.0,back)*(1-P(t,10.85,11.1));on(tp,cl(c));tp.style.transform=`translateY(${120*(1-c)}px) scale(${mix(.85,1,c)})`;const q=[9.35,10.15].filter(x=>t>=x-.25).pop();let d=0,r=1;if(q){d=t<q?P(t,q-.25,q):1-P(t,q+.12,q+.4);r=cl((t-q)/.5)}tp.querySelector('.td').style.transform=`scale(${1.25-.35*d})`;tp.querySelector('.td').style.opacity=.35+.65*d;tp.querySelector('.tr').style.opacity=q&&t>=q?1-r:0;tp.querySelector('.tr').style.transform=`scale(${.8+1.5*out(r)})`;tp.querySelector('.tk').style.opacity=q&&t>=q?1-P(t,q+.45,q+.62)*(q<10?1:0):0;
 const [mx,my]=pos(t);cs.style.left=mx+'px';cs.style.top=my+'px';cs.style.opacity=(t>23.6&&t<25.3)||(t>8.7&&t<11)?0:1;const k=CL.filter(c=>t>=c[0]).pop(),qq=k?cl((t-k[0])/.4):1;cs.style.transform=`scale(${qq<.35?.86:1})`;if(k){rip.style.left=k[1]+'px';rip.style.top=k[2]+'px'}on(rip,qq<1?1-qq:0);rip.style.transform=`scale(${.5+1.1*out(qq)})`;
 [[4.3,11.0],[11.1,17.4],[17.5,25.3],[25.4,33.1]].forEach((s,i)=>SEG[i].style.width=100*cl((t-s[0])/(s[1]-s[0]))+'%');
 const n=CAPS.findIndex(k=>t>=k[0]&&t<k[1]);if(n!==cur){cur=n;cap.innerHTML='';if(n>=0)CAPS[n][2].match(/#\d|\*[^*]+\*|[^\s*]+/g).forEach(w=>{const e=document.createElement('span');if(w[0]=='#'){e.className='num';e.textContent=w[1]}else if(w[0]=='*'){e.className='wd hl';e.textContent=w.replace(/\*/g,'')}else{e.className='wd';e.textContent=w}cap.append(e,' ')})}
 if(n>=0){const [a,b]=CAPS[n];const L=[...cap.children],st=Math.min(.13,(b-a)*.35/L.length);L.forEach((e,i)=>{const k=P(t,a+i*st,a+i*st+.24,out);e.style.opacity=k;e.style.transform=`translateY(${26*(1-k)}px) scale(${e.className=='wd'?1:mix(.8,1,k)})`;e.style.filter=k<1?`blur(${9*(1-k)}px)`:'none'});cap.style.opacity=1-P(t,b-.12,b)}
 const Q=P(t,35.8,36.3);const vw=document.getElementById('view');vw.style.opacity=1-Q;vw.style.transform=`scale(${1-.08*Q})`;document.getElementById('top').style.opacity=1-Q;const en=document.getElementById('end');en.style.display=Q>0?'block':'none';if(!en.innerHTML)en.innerHTML='<div class=a style="left:0;top:640px;width:1080px;text-align:center;font:600 64px Pop;color:#12140d">Aisi aur tips ke liye</div><div class=a style="left:0;top:760px;width:1080px;text-align:center"><span style="display:inline-block;background:#CAF23E;color:#12140d;border-radius:40px;padding:22px 52px;font:700 104px/120px Pop">FOLLOW</span></div><div class=a style="left:0;top:980px;width:1080px;text-align:center;font:700 74px Pop;color:#12140d">To The Point Tech</div>';[...en.children].forEach((e,i)=>{const k=P(t,36.1+.16*i,36.55+.16*i,back);e.style.opacity=cl(k*1.5);e.style.transform=`translateY(${50*(1-k)}px) scale(${mix(.85,1,k)})`});
};window.END=END;
