const END=40.2;
const CAPS=[[.1,2.2,'Windows 11 ki *5 settings* foran badlein'],[2.3,4.3,'Sirf *5 minute* ka kaam'],
[4.4,5.8,'#1 *Start button* left par'],[5.9,7.5,'*Personalization,* phir *Taskbar*'],[7.6,9.3,'Taskbar alignment: *Left*'],[9.4,11.2,'Start ab *hamesha ek jagah*'],
[11.3,12.8,'#2 Faltu *notifications* band'],[12.9,14.0,'*System,* Notifications'],[14.1,15.6,'Sirf *zaroori apps* ON'],[15.7,17.4,'*Tips* wale box bhi khali'],
[17.5,18.8,'#3 Microsoft ke *ads* band'],[18.9,20.6,'*Recommendations* *& offers*'],[20.7,22.9,'Ye *4 switch* OFF karein'],
[23.0,24.4,'#4 *Default browser* badlein'],[24.5,25.6,'*Apps,* Default apps'],[25.7,27.2,'Chrome, phir *Set default*'],[27.3,29.0,'Ab har link *Chrome* mein'],
[29.1,30.5,'#5 *Taskbar* saaf karein'],[30.6,32.0,'*Task view, Widgets* OFF'],[32.1,33.7,'Search ko bhi *Hide*'],[33.8,35.6,'Dekhein, kitna *clean!*'],
[35.7,37.6,'Save karein, *naye PC* par kaam aayega']];
const el=id=>win.querySelector(`[data-id="${id}"]`);const off=(e)=>{if(typeof e=='string')e=el(e);let x=0,y=0,n=e;while(n&&n!==scr){x+=n.offsetLeft;y+=n.offsetTop;n=n.offsetParent}return[x,y,e.offsetWidth,e.offsetHeight]};
// pages: id, from
const PGS=[['home',0],['pers',6.05],['task',6.75],['sys',12.75],['noti',13.45],['priv',19.1],['reco',19.95],['apps',24.6],['def',25.3],['chr',26.05],['pers',30.05],['task',30.7],['z',99]];
// scrolling inside a page: page index, time from, to, height
const SC=[[2,7.05,7.45,190],[4,14.0,14.05,0],[4,15.6,16.1,310]];
const at=(id,s=0,fx=.5)=>{const o=off(id);return[o[0]+o[2]*fx,o[1]+o[3]/2-s]};
const hbp=()=>at(win.querySelector('.hb'));const tiX=i=>{let x=(1200-TI.reduce((a,k)=>a+k.w+6,0))/2;for(let j=0;j<i;j++)x+=TI[j].w+6;return x+TI[i].w/2};
let CL;const mk=()=>{const sg=off(sm.querySelector('.sgo'));CL=[[2.9,tiX(0),661],[3.75,sg[0]+sg[2]/2,sg[1]+sg[3]/2],
 [5.3,...hbp()],[5.95,...at('nv_Personalization',0,.4)],[6.65,...at('p8',0,.45)],[7.6,...at('ddA',190)],[8.35,...mP(mA,0)],
 [11.9,...hbp()],[12.6,...at('nv_System',0,.4)],[13.35,...at('s3',0,.45)],[14.35,...at('N_od')],[14.85,...at('N_ed')],[15.3,...at('N_ou')],[16.35,...at('k_c2',310)],[16.8,...at('k_c3',310)],
 [18.2,...hbp()],[18.95,...at('nv_Privacy',0,.4)],[19.8,...at('v3',0,.45)],[20.95,...at('R1')],[21.35,...at('R3')],[21.75,...at('R5')],[22.15,...at('R6')],
 [23.7,...hbp()],[24.45,...at('nv_Apps',0,.4)],[25.15,...at('a3',0,.45)],[25.9,...at('d2',0,.45)],[26.7,...at('sd')],
 [29.3,...hbp()],[29.9,...at('nv_Personalization',0,.4)],[30.55,...at('p8',0,.45)],[31.2,...at('TV')],[31.65,...at('WG')],[32.35,...at('ddS')],[33.0,...mP(mS,0)]]};
const mP=(m,i)=>{const o=off(m.children[i]);return[o[0]+o[2]*.4,o[1]+o[3]/2]};
const FA=[600,500,.85],Z=1.62,X=535;const CAM=[[0,...FA],[.35,...FA],[1.0,905,520,1.62],[2.0,905,520,1.62],[2.8,600,480,1.45],[3.5,600,420,1.5],[4.2,X,330,Z],[8.6,X,330,Z],[9.2,392,545,1.38],[10.9,392,545,1.38],[11.5,X,330,Z],[17.2,X,330,Z],[17.6,X,330,Z],[27.0,X,330,Z],[27.5,600,340,1.18],[28.7,600,340,1.18],[29.2,X,330,Z],[33.3,X,330,Z],[33.95,356,570,1.52],[35.4,356,570,1.52],[36.0,...FA],[99,...FA]];
const kf=(L,t)=>{let i=0;while(i<L.length-2&&t>L[i+1][0])i++;const a=L[i],b=L[i+1],k=io(cl((t-a[0])/(b[0]-a[0])));return a.slice(1).map((v,j)=>j==2?Math.exp(mix(Math.log(v),Math.log(b[j+1]),k)):mix(v,b[j+1],k))};
const hx=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16)),mc=(a,b,k)=>{a=hx(a);b=hx(b);return`rgb(${a.map((v,i)=>Math.round(mix(v,b[i],k)))})`};
const cap=document.getElementById('cap');let cur=-1;const on=(e,k)=>{e.style.opacity=k;e.style.display=k<.004?'none':''};
const TGT={N_od:14.4,N_ed:14.9,N_ou:15.35,R1:21.0,R3:21.4,R5:21.8,R6:22.2,TV:31.25,WG:31.7},HOV=[['p8',6.65],['s3',13.35],['v3',19.8],['a3',25.15],['d2',25.9],['p8',30.55]],NVS=[[5.95,'nv_Personalization'],[12.6,'nv_System'],[18.95,'nv_Privacy'],[24.45,'nv_Apps'],[29.9,'nv_Personalization']];
{const a=off('ddA'),w=off(win);mA.style.left=a[0]-w[0]+'px';mA.style.top=a[1]-w[1]-190-2+'px';const b=off('ddS');mS.style.left=b[0]-w[0]-60+'px';mS.style.top=b[1]-w[1]+38+'px'}
window.draw=t=>{if(!CL)mk();
 const [cx,cy,z]=kf(CAM,t);cam.style.transform=`translate(${540-cx*z}px,${775-cy*z}px) scale(${z})`;
 // taskbar: what is left, centre or left
 const lf=P(t,8.45,9.75),hid={tv:P(t,31.3,31.65),se:P(t,33.05,33.5)};const ws=TI.map(k=>(k.w+6)*(1-(hid[k.id]||0)));const tot=ws.reduce((a,b)=>a+b,0),wh=P(t,31.75,32.1);let x=mix((1200-tot)/2,mix(128,10,wh),lf);TI.forEach((k,i)=>{k.e.style.left=x+'px';const o=1-(hid[k.id]||0);k.e.style.opacity=o;k.e.style.transform=`scale(${mix(.6,1,o)})`;x+=ws[i]});wg.style.opacity=1-wh;wg.style.transform=`translateY(${34*wh}px)`;
 const act=t>3.9&&t<27.35||t>29&&t<35.2;TI[7].e.style.background=act?'#ffffffb0':'';TI[0].e.style.background=t>2.95&&t<3.85?'#ffffffb0':'';
 // toasts at the start
 TO.forEach((e,i)=>{const a=.35+.35*i,k=P(t,a,a+.4,out)*(1-P(t,2.3+.08*i,2.6+.08*i));e.style.transform=`translateX(${370*(1-k)}px)`;e.style.display=k<.003?'none':''});
 // start menu, window
 const s1=P(t,2.98,3.35,out)*(1-P(t,3.82,4.05));on(sm,s1);sm.style.transform=`translateY(${60*(1-s1)}px)`;
 const w=P(t,3.9,4.3,out)*(1-P(t,27.05,27.3))+P(t,28.75,29.05,out)*(1-P(t,35.45,35.75));on(win,cl(w));win.style.transform=`scale(${mix(.9,1,cl(w))}) translateY(${26*(1-cl(w))}px)`;const b=P(t,27.2,27.6,out)*(1-P(t,28.6,28.85));on(bw,b);bw.style.transform=`scale(${mix(.88,1,b)})`;
 // pages
 let pi=0;PGS.forEach((p,i)=>{if(t>=p[1])pi=i});const id=PGS[pi][0],k=pi?P(t,PGS[pi][1],PGS[pi][1]+.3,out):1;for(const q in pgs){pgs[q].style.display=q==id?'block':'none'}const sc=SC.filter(s=>s[0]==pi).reduce((a,s)=>a+s[3]*P(t,s[1],s[2]),0);const inn=pgs[id].querySelector('.in');inn.style.transform=`translateY(${-sc+44*(1-k)}px)`;inn.style.opacity=k;pgs[id].querySelector('.bc').style.opacity=k;
 // side menu
 const nv=NVS.reduce((a,n,i)=>{const s=[5.3,11.9,18.2,23.7,29.3][i];return Math.max(a,P(t,s+.04,s+.34,out)*(1-P(t,n[0]+.1,n[0]+.32)))},0);nav.style.transform=`translateX(${-330*(1-nv)}px)`;nav.style.display=nv<.003?'none':'';win.querySelectorAll('.nr').forEach(e=>{const h=NVS.some(n=>n[1]==e.dataset.id&&t>n[0]-.18&&t<n[0]+.4);e.style.background=h?'#dfe3ec':''});
 win.querySelector('.hb').style.background=[5.3,11.9,18.2,23.7,29.3].some(s=>t>s-.15&&t<s+.2)?'#e2e5ec':'';
 HOV.forEach(h=>{el(h[0]).style.background=''});HOV.forEach(h=>{if(t>h[1]-.2&&t<h[1]+.15)el(h[0]).style.background='#eceef4'});
 // switches
 win.querySelectorAll('.tg').forEach(e=>{let k=+e.dataset.on;const T=TGT[e.dataset.id];if(T)k=1-P(t,T,T+.18);e.style.background=k>.02?mc('#f3f4f8','#0067c0',k):'transparent';e.style.borderColor=mc('#8a8a8e','#0067c0',k);e.firstChild.style.left=mix(3,23,k)+'px';e.firstChild.style.background=mc('#5d5d5f','#ffffff',k);e.previousSibling.textContent=k>.5?'On':'Off'});
 [['c1',99],['c2',16.4],['c3',16.85]].forEach(([i,T])=>{const e=el('k_'+i),o=t<T;e.style.background=o?'#0067c0':'#fff';e.style.border=o?'none':'1.500px solid #8a8a8e';e.textContent=o?'✓':''});
 // drop-down menus
 const bx=win.querySelector('.bx');on(mA,P(t,7.65,7.85,out)*(1-P(t,8.4,8.55)));on(mS,P(t,32.4,32.6,out)*(1-P(t,33.05,33.2)));el('ddA').firstChild.textContent=t>8.4?'Left':'Center';el('ddS').firstChild.textContent=t>33.05?'Hide':'Search box';mA.children[0].style.background=t>8.1?'#e4e7ee':'';mS.children[0].style.background=t>32.75?'#e4e7ee':'';
 // default browser
 const dd=t>26.75;pgs.chr.querySelector('.ok').style.opacity=dd?1:0;const sd=el('sd');sd.style.color=dd?'#a0a0a5':'#1b1b1b';sd.style.background=t>26.7&&t<26.85?'#e4e7ee':'#fff';pgs.chr.querySelectorAll('.ft').forEach((e,i)=>{const c=dd&&t>26.8+.08*i;e.querySelector('.fi').innerHTML=im(c?'chrome':'edge',25);e.querySelector('.fn').textContent=c?'Google Chrome':'Microsoft Edge';e.querySelector('.fs').textContent=c?'Chrome HTML Document':'Microsoft Edge HTML Document'});
 // mouse pointer goes from click to click
 let A=[0,840,520],Bp=null;for(const c of CL){if(t>=c[0])A=c;else{Bp=c;break}}let mx=A[1],my=A[2];const rest=[[8.35,9.4,700,470],[15.3,0,0,0],[22.15,22.9,560,560],[26.7,27.3,900,520],[33.0,33.8,760,500]].find(r=>r[0]==A[0]&&r[1]);if(rest){const k=P(t,A[0]+.25,rest[1]);mx=mix(mx,rest[2],k);my=mix(my,rest[3],k);A=[A[0],mx,my]}
 if(Bp){const d=Math.min(.55,(Bp[0]-A[0])*.8),k=P(t,Bp[0]-.06-d,Bp[0]-.06);mx=mix(mx,Bp[1],k);my=mix(my,Bp[2],k)-18*Math.sin(3.14*k)}cs.style.left=mx+'px';cs.style.top=my+'px';const c=CL.filter(c=>t>=c[0]).pop();const q=c?cl((t-c[0])/.4):1;cs.style.transform=`scale(${q<.35?.86:1})`;if(c){rip.style.left=c[1]+'px';rip.style.top=c[2]+'px'}on(rip,q<1?1-q:0);rip.style.transform=`scale(${.5+1.1*out(q)})`;
 [[4.4,11.2],[11.3,17.4],[17.5,22.9],[23,29],[29.1,35.6]].forEach((s,i)=>SEG[i].style.width=100*cl((t-s[0])/(s[1]-s[0]))+'%');
 const n=CAPS.findIndex(k=>t>=k[0]&&t<k[1]);if(n!==cur){cur=n;cap.innerHTML='';if(n>=0)CAPS[n][2].match(/#\d|\*[^*]+\*|[^\s*]+/g).forEach(w=>{const e=document.createElement('span');if(w[0]=='#'){e.className='num';e.textContent=w[1]}else if(w[0]=='*'){e.className='wd hl';e.textContent=w.replace(/\*/g,'')}else{e.className='wd';e.textContent=w}cap.append(e,' ')})}
 if(n>=0){const [a,b]=CAPS[n];const E=[...cap.children],st=Math.min(.13,(b-a)*.35/E.length);E.forEach((e,i)=>{const k=P(t,a+i*st,a+i*st+.24,out);e.style.opacity=k;e.style.transform=`translateY(${26*(1-k)}px) scale(${e.className=='wd'?1:mix(.8,1,k)})`;e.style.filter=k<1?`blur(${9*(1-k)}px)`:'none'});cap.style.opacity=1-P(t,b-.12,b)}
 const Q=P(t,37.6,38.1);const vw=document.getElementById('view');vw.style.opacity=1-Q;vw.style.transform=`scale(${1-.08*Q})`;document.getElementById('top').style.opacity=1-Q;const en=document.getElementById('end');en.style.display=Q>0?'block':'none';if(!en.innerHTML)en.innerHTML='<div class=a style="left:0;top:640px;width:1080px;text-align:center;font:600 64px Pop;color:#12140d">Aisi aur tips ke liye</div><div class=a style="left:0;top:760px;width:1080px;text-align:center"><span style="display:inline-block;background:#CAF23E;color:#12140d;border-radius:40px;padding:22px 52px;font:700 104px/120px Pop">FOLLOW</span></div><div class=a style="left:0;top:980px;width:1080px;text-align:center;font:700 74px Pop;color:#12140d">To The Point Tech</div><div class=a style="left:0;top:1700px;width:1080px;text-align:center;font:500 34px Pop;color:#12140d88">Source: PCWorld</div>';[...en.children].forEach((e,i)=>{const k=P(t,37.9+.16*i,38.35+.16*i,back);e.style.opacity=cl(k*1.5);e.style.transform=`translateY(${50*(1-k)}px) scale(${mix(.85,1,k)})`});
};window.END=END;
