const END=37.6;
const CAPS=[[.1,2.3,'iPhone ki *4 settings* abhi badlein'],[2.4,4.4,'Naya phone ho ya *purana*'],
[4.5,6.5,'#1 Apps ko aap ki *exact jagah* pata hai?'],[6.6,8.5,'*Settings, Apps,* Instagram'],[8.6,9.9,'*Location* kholein'],[10.0,11.2,'*Precise Location* band'],[11.3,13.4,'Ab sirf *andaza,* exact nahi'],
[13.5,14.9,'#2 *Battery* ki life bachayein'],[15.0,16.2,'Battery mein *Charging*'],[16.3,17.6,'Limit *80%* par layein'],[17.7,19.3,'80% par charging *ruk jayegi*'],[19.4,20.9,'iPhone 15 aur *naye models* mein'],
[21.0,22.9,'#3 Call ka *chota banner?*'],[23.0,24.6,'*Apps, Phone,* Incoming Calls'],[24.7,26.0,'*Full Screen* chunein'],[26.1,28.0,'Ab call *poori screen* par'],
[28.1,29.7,'#4 *Display* setting kholein'],[29.8,31.0,'*Dark* chunein'],[31.1,33.0,'Raat ko aankhon ko *aaram*'],[33.1,35.0,'Save karein, *dost ko bhejein*']];
const off=(id)=>{const e=se.querySelector(`[data-id="${id}"]`);let x=0,y=0,n=e;while(n&&n!==se){x+=n.offsetLeft;y+=n.offsetTop;n=n.offsetParent}return[x,y,e.offsetWidth,e.offsetHeight,e]};
const bd=root.querySelector('.bd'),SM=bd.offsetHeight-874;const oA=off('apps')[1],oB=off('battery')[1],oD=off('disp')[1];const sA=SM,sD=oD-470;
// pages: element, slides in, all slide out (back to the list)
const NAV=[[ap1,7.0,13.5],[insta,7.95,13.5],[loc,9.0,13.5],[batp,14.45,20.95],[chp,15.55,20.95],[ap2,22.85,28.1],[php,23.55,28.1],[incp,24.25,28.1],[dsp,28.95,99]];
const scr=t=>sA*(P(t,5.85,6.55)-P(t,13.5,13.9)+P(t,21.95,22.45)-P(t,28.05,28.4))+sD*P(t,28.05,28.45);
const mid=(id,fx=.5,sc=0)=>{const o=off(id);return[o[0]+o[2]*fx,o[1]+o[3]/2-sc]};
const KX=v=>14.5+75.5*(v-80)/5+16;const T=(t,p,d=.1)=>[t,p[0],p[1],d];
const TAPS=[T(5.2,[61,427]),T(6.85,mid('apps',.45,sA)),T(7.8,mid('a_instagram',.4)),T(8.85,mid('loc',.4)),T(10.35,mid('T1')),T(14.3,mid('battery',.4)),T(15.4,mid('chg',.35)),T(22.7,mid('apps',.45,sA)),T(23.4,mid('b_phone',.4)),T(24.1,mid('inc',.4)),T(25.05,mid('fs')),T(28.8,mid('disp',.4,sD)),T(30.1,mid('da'))];
const FA=[215,451,1.27],z=1.9;const CAM=[[0,...FA],[4.7,...FA],[5.15,...FA],[5.9,215,500,z],[7.9,215,500,z],[8.5,215,300,z],[9.0,215,300,z],[9.6,215,420,z],[10.7,215,420,z],[11.2,215,520,1.5],[13.3,215,520,1.5],[13.9,215,380,z],[14.5,215,380,z],[15.2,215,400,z],[15.9,215,320,z],[17.4,215,320,z],[17.9,215,500,1.5],[20.7,215,500,1.5],[21.2,215,300,1.6],[22.0,215,300,1.6],[22.4,215,600,z],[23.0,215,600,z],[23.5,215,480,z],[24.1,215,440,z],[24.6,215,330,z],[25.4,215,330,z],[26.0,...FA],[27.9,...FA],[28.4,215,470,z],[28.9,215,470,z],[29.5,215,340,z],[30.9,215,340,z],[31.5,...FA],[99,...FA]];
const kf=(L,t)=>{let i=0;while(i<L.length-2&&t>L[i+1][0])i++;const a=L[i],b=L[i+1],k=io(cl((t-a[0])/(b[0]-a[0])));return a.slice(1).map((v,j)=>j==2?Math.exp(mix(Math.log(v),Math.log(b[j+1]),k)):mix(v,b[j+1],k))};
const hx=h=>[1,3,5].map(i=>parseInt(h.substr(i,2),16)),mc=(a,b,k)=>{a=hx(a);b=hx(b);return`rgb(${a.map((v,i)=>Math.round(mix(v,b[i],k)))})`};
const cap=document.getElementById('cap');let cur=-1;const on=(e,k,sc)=>{e.style.opacity=k;e.style.display=k<.004?'none':'';if(sc!==undefined)e.style.transform=`scale(${mix(sc,1,k)})`};
const hot=['','apps','a_instagram','loc','','battery','chg','apps','b_phone','inc','','disp',''];const HR=hot.map(h=>h?se.querySelector(`[data-id="${h}"]`):null);
const togs=[...se.querySelectorAll('.tog')];
window.draw=t=>{
 const [cx,cy,zz]=kf(CAM,t);cam.style.transform=`translate(${540-cx*zz}px,${770-cy*zz}px) scale(${zz})`;
 // dark mode
 const D=P(t,30.15,30.6),b=document.body.style;b.setProperty('--bg',mc('#f2f2f7','#000000',D));b.setProperty('--card',mc('#ffffff','#1c1c1e',D));b.setProperty('--tx',mc('#111111','#ffffff',D));b.setProperty('--sub',mc('#6d6d72','#98989f',D));b.setProperty('--ln',D>.5?'#48484a99':'#c6c6c866');dk.style.opacity=D;ds.style.opacity=.55*D;SEG.forEach(e=>e.style.background=mc('#12140d','#caf23e',D));cap.style.color=mc('#12140d','#ffffff',D);
 // home screen
 A.ic.forEach((e,i)=>{e.style.transform=`scale(${1.2*(i==4&&t>5.2&&t<5.4?.88:1)})`;e.querySelector('.lab').style.opacity=0;e.querySelector('.min').style.display='none'});A.D.forEach(e=>{e.style.transform='scale(1.14)';e.querySelector('.min').style.display='none'});A.w1.querySelector('.min').style.display='none';A.w1.querySelector('.lab').style.opacity=0;const ro=P(t,1.5,2.05)-P(t,3.3,3.85);A.w1.querySelector('.roll').style.transform=`translateY(${-165*ro}px)`;const sd=A.w1.querySelector('.sd');sd.children[0].style.opacity=mix(1,.4,ro);sd.children[1].style.opacity=mix(.4,1,ro);A.s.querySelector('.pd').innerHTML='';
 // Settings opens and closes
 const V=P(t,5.3,5.8,out)*(1-P(t,31.4,31.95));se.style.display=V<.001?'none':'block';if(V>=.001){se.style.transformOrigin='0 0';se.style.transform=`translate(${mix(30,0,V)}px,${mix(396,0,V)}px) scale(${mix(.155,1,V)})`;se.style.height=mix(402,874,cl(V*1.15))+'px';se.style.borderRadius=mix(94,55,V)+'px';se.style.opacity=cl(V*6)}
 bd.style.transform=`translateY(${-scr(t)}px)`;
 let deep=0;NAV.forEach(([e,a,z],i)=>{const k=P(t,a,a+.42,out)*(1-P(t,z,z+.35,out));e.style.display=k<.002?'none':'block';e.style.transform=`translateX(${402*(1-k)}px)`;const nx=NAV[i+1];e._k=k});
 const lead=(i)=>{const n=NAV[i+1];return n&&n[2]==NAV[i][2]?n[0]._k:0};NAV.forEach(([e],i)=>{if(e._k>.002)e.style.transform=`translateX(${402*(1-e._k)-110*lead(i)}px)`});root.style.transform=`translateX(${-110*Math.max(...[0,3,5,8].map(i=>NAV[i][0]._k))}px)`;
 HR.forEach((e,i)=>{if(e)e.style.background=''});HR.forEach((e,i)=>{if(e&&t>=TAPS[i][0]&&t<TAPS[i][0]+.45)e.style.background='#8a8a8e44'});
 togs.forEach(e=>{const id=e.dataset.id;let k=+e.dataset.on;if(id=='T1')k=1-P(t,10.4,10.65,out);if(id=='T2')k=1-P(t,16.9,17.1);e.style.background=mc(D>.5?'#39393d':'#e4e4e6','#34c759',k);e.firstChild.style.transform=`translateX(${20*k}px)`});
 // charge limit slider
 const v=100-20*P(t,16.45,17.25),kn=chp.querySelector('.kn');kn.style.left=(34+75.5*(v-80)/5-20+1)+'px';chp.querySelectorAll('.lt').forEach((e,i)=>{const n=Math.abs(80+5*i-v)<2.5;e.style.fontWeight=n?700:500;e.style.color=n?'var(--tx)':'#8a8a8e'});
 // options
 const rd=(id,k)=>{se.querySelector(`[data-id="${id}"] .rd svg`).style.opacity=k};const fs=P(t,25.1,25.25);rd('ba',1-fs);rd('fs',fs);rd('li',t>30.15?0:1);rd('da',t>30.15?1:0);
 // calls
 const bn=P(t,21.05,21.45,back)*(1-P(t,21.75,22.0));ban.style.display=cl(bn)<.004?'none':'flex';ban.style.transform=`translateY(${-130*(1-bn)}px) scale(${.7+.3*cl(bn)})`;const fu=P(t,25.85,26.3,out)*(1-P(t,27.75,28.05));on(full,fu);full.style.transform=`scale(${mix(1.12,1,fu)})`;A.d.style.transform=(t>21.1&&t<21.75)||(t>26.1&&t<27.6)?`translateX(${1.3*Math.sin((window.RT||t)*130)}px)`:'';A.s.querySelector('.isl').style.display=ban.style.display=='none'?'':'none';
 // cards with the effect
 const c1=P(t,10.95,11.4,back)*(1-P(t,13.2,13.5)),far=P(t,11.75,12.35);on(card1,cl(c1));card1.style.transform=`translateY(${120*(1-c1)}px) scale(${mix(.85,1,c1)})`;card1.querySelector('.pin').style.opacity=1-far;card1.querySelector('.big').setAttribute('r',mix(12,118,far));card1.querySelector('.big').style.opacity=far>0?1:0;card1.querySelector('.l1 span').textContent=far<.5?'Exact location':'Approximate location';
 const c2=P(t,17.5,17.95,back)*(1-P(t,20.7,21.0)),pw=mix(46,80,P(t,17.9,19.2,x=>x));on(card2,cl(c2));card2.style.transform=`translateY(${120*(1-c2)}px) scale(${mix(.85,1,c2)})`;card2.querySelector('.bf').setAttribute('width',200*pw/100*1.03);card2.querySelector('.pc').textContent=Math.round(pw)+'%'+(t>19.2?' ✓':'');
 // finger
 let F=null;TAPS.forEach(k=>{if(t>k[0]-.4&&t<k[0]+k[3]+.38){const a=P(t,k[0]-.4,k[0]-.04,out),o=P(t,k[0]+k[3]+.08,k[0]+k[3]+.33);F=[mix(k[1]+26,k[1],a),mix(k[2]+46,k[2],a),a*(1-o),t>=k[0]&&t<k[0]+k[3]+.04,k]}});
 if(t>16.0&&t<17.65){const y=120+chp.querySelector('.kn').parentNode.offsetTop+32,a=P(t,16.0,16.35,out),o=P(t,17.35,17.6);F=[16+35+75.5*(v-80)/5,mix(y+40,y,a),a*(1-o),t>16.35&&t<17.35,[16.35,16+35+302,y,1]]}
 if(t>5.8&&t<6.6||t>21.9&&t<22.5){const q=t<10?5.8:21.9,k=P(t,q+.05,q+.5);F=[215,mix(640,330,k),Math.sin(cl((t-q)/.65)*3.14),1,[99,0,0,0]]}
 if(t>31.15&&t<31.9){const k=P(t,31.2,31.6);F=[201,mix(850,560,k),Math.sin(cl((t-31.15)/.6)*3.14),1,[99,0,0,0]]}
 if(F&&F[2]>.004){on(dot,F[2]);dot.style.left=F[0]+'px';dot.style.top=F[1]+'px';dot.style.transform=`scale(${F[3]?.78:1})`;const r=cl((t-F[4][0])/.45);rip.style.left=F[4][1]+'px';rip.style.top=F[4][2]+'px';on(rip,t>F[4][0]?1-r:0);rip.style.transform=`scale(${.8+1.3*out(r)})`}else{on(dot,0);on(rip,0)}
 [[4.5,13.4],[13.5,20.95],[21,28.05],[28.1,33]].forEach((s,i)=>SEG[i].style.width=100*cl((t-s[0])/(s[1]-s[0]))+'%');
 const n=CAPS.findIndex(k=>t>=k[0]&&t<k[1]);if(n!==cur){cur=n;cap.innerHTML='';if(n>=0)CAPS[n][2].match(/#\d|\*[^*]+\*|[^\s*]+/g).forEach(w=>{const e=document.createElement('span');if(w[0]=='#'){e.className='num';e.textContent=w[1]}else if(w[0]=='*'){e.className='wd hl';e.style.color='#12140d';e.textContent=w.replace(/\*/g,'')}else{e.className='wd';e.textContent=w}cap.append(e,' ')})}
 if(n>=0){const [a,b]=CAPS[n];const E=[...cap.children],st=Math.min(.13,(b-a)*.4/E.length);E.forEach((e,i)=>{const k=P(t,a+i*st,a+i*st+.24,out);e.style.opacity=k;e.style.transform=`translateY(${26*(1-k)}px) scale(${e.className=='wd'?1:mix(.8,1,k)})`;e.style.filter=k<1?`blur(${9*(1-k)}px)`:'none'});cap.style.opacity=1-P(t,b-.14,b)}
 const Z=P(t,35.0,35.5);const vw=document.getElementById('view');vw.style.opacity=1-Z;vw.style.transform=`scale(${1-.08*Z})`;document.getElementById('top').style.opacity=1-Z;const en=document.getElementById('end');en.style.display=Z>0?'block':'none';if(!en.innerHTML)en.innerHTML='<div class=a style="left:0;top:640px;width:1080px;text-align:center;font:600 64px Pop;color:#fff">Aisi aur tips ke liye</div><div class=a style="left:0;top:760px;width:1080px;text-align:center"><span style="display:inline-block;background:#CAF23E;color:#12140d;border-radius:40px;padding:22px 52px;font:700 104px/120px Pop">FOLLOW</span></div><div class=a style="left:0;top:980px;width:1080px;text-align:center;font:700 74px Pop;color:#fff">To The Point Tech</div><div class=a style="left:0;top:1700px;width:1080px;text-align:center;font:500 34px Pop;color:#ffffff99">Source: CNET</div>';[...en.children].forEach((e,i)=>{const k=P(t,35.3+.16*i,35.75+.16*i,back);e.style.opacity=cl(k*1.5);e.style.transform=`translateY(${50*(1-k)}px) scale(${mix(.85,1,k)})`});
};window.END=END;
