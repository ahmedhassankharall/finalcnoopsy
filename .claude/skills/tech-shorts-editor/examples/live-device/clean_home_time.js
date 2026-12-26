// everything on screen follows only from the time t (seconds)
const END=36.4;
const CAPS=[[.1,2.65,'Dost ka iPhone itna *clean* kyun?'],[2.75,4.9,'Same iPhone. Bas *4 settings*'],
[5.0,6.65,'#1 Home Screen ko *hold* karein'],[6.75,8.2,'Upar *Edit,* phir *Customize*'],[8.3,9.65,'Kone mein *size* wala button'],[9.75,11.65,'Icons bare, *naam gayab*'],
[11.75,13.1,'#2 *Settings* kholein'],[13.2,14.95,'*Home Screen &* *App Library*'],[15.05,16.55,'*App Library Only* chunein'],[16.65,18.6,'Naye apps ab Home par *nahi* aayenge'],
[18.7,20.6,'#3 Phir hold, neeche *dots* par tap'],[20.7,23.1,'Faltu pages se *tick hata dein*'],[23.2,25.2,'Apps *App Library* mein safe hain'],
[25.3,27.4,'#4 Ek widget *doosre par* rakhein'],[27.5,30.1,'2 widgets ki jagah *1 Stack*'],[30.2,32.2,'Ab dono *bilkul same!*'],[32.3,34.2,'Us dost ko bhejein jis ke *9 pages* hain']];
// camera: time, point in stage (phone A = 0..430 x 0..902), zoom
const OV=[446,470,1.155],FA=[215,451,1.27];
const CAM=[[0,...OV],[4.5,...OV],[5.2,...FA],[6.5,...FA],[7.05,150,215,2.35],[8.05,150,215,2.35],[8.65,225,690,2.05],[9.45,225,690,2.05],[10.0,...FA],[13.25,...FA],[14.0,215,560,2.1],[14.75,215,560,2.1],[15.3,215,235,2.25],[17.3,215,235,2.25],[17.95,...FA],[20.0,...FA],[25.4,...FA],[25.95,215,300,1.95],[27.3,215,300,1.95],[28.2,...FA],[29.9,...FA],[30.7,...OV],[99,...OV]];
// taps: time, x, y (screen of phone A), length of the press
const ROWY=640;const TAPS=[[5.45,201,694,.75],[7.15,55,67,.1],[7.85,120,134,.1],[9.2,343,630,.1],[10.65,201,330,.1],[11.2,345,67,.1],[12.35,61,527,.1],[14.3,190,ROWY,.1],[15.85,190,236,.1],[19.05,201,694,.6],[20.15,201,738,.1],[21.35,0,0,.08,1],[21.75,0,0,.08,2],[22.15,0,0,.08,3],[22.55,0,0,.08,4],[23.25,345,67,.1],[28.0,345,67,.1]].map(k=>{if(k[4]){k[1]=TH[k[4]][2];k[2]=TH[k[4]][3]}return k});
const kf=(L,t)=>{let i=0;while(i<L.length-2&&t>L[i+1][0])i++;const a=L[i],b=L[i+1],k=io(cl((t-a[0])/(b[0]-a[0])));return a.slice(1).map((v,j)=>j==2?Math.exp(mix(Math.log(v),Math.log(b[j+1]),k)):mix(v,b[j+1],k))};
const cap=document.getElementById('cap');let cur=-1;
const lst=se.querySelector('.lst'),r0=[...lst.querySelectorAll('.row')].find(r=>/App Library/.test(r.textContent));let top0=0;{let e=r0;while(e!==lst){top0+=e.offsetTop;e=e.offsetParent}}const SCR=top0+26-ROWY;
const on=(e,k,sc)=>{e.style.opacity=k;e.style.visibility=k<.004?'hidden':'visible';if(sc!==undefined)e.style.transform=`scale(${mix(sc,1,k)})`};
const pr=(t,i)=>{const k=TAPS[i];return t>=k[0]&&t<k[0]+k[3]+.12};
window.draw=t=>{
 // camera
 const [cx,cy,z]=kf(CAM,t);cam.style.transform=`translate(${540-cx*z}px,${770-cy*z}px) scale(${z})`;const f=Math.max(cl((z-1.155)/.115),0);B.d.style.opacity=1-.72*f;[c1,c2].forEach((c,i)=>on(c,(1-f)*P(t,.25+.15*i,.6+.15*i,out)));
 // intro: phone A is swiped through its pages
 const pg=P(t,.55,.95,out)+P(t,1.05,1.45,out)+P(t,1.55,1.95,out)-3*P(t,2.45,3.0);A.st.style.transform=`translateX(${-402*pg}px)`;
 // edit mode
 const J=P(t,6.05,6.3,out)-P(t,11.25,11.5,out)+P(t,19.55,19.8,out)-P(t,28.05,28.3,out);const L=P(t,9.27,9.85,back);
 const S=P(t,27.25,27.75);// widgets stacked
 A.ic.forEach((e,i)=>{const w=J*1.5*Math.sin((window.RT||t)*21+i*2.1),y=Y(4+(i>>2))-200*P(t,27.3,27.95+.03*i);e.style.top=y+'px';const press=i==4&&pr(t,6)?.88:1;e.style.transform=`rotate(${w}deg) scale(${(1+.2*L)*press})`;const l=e.querySelector('.lab');l.style.opacity=1-cl(L*1.6);const m=e.querySelector('.min');m.style.transform=`scale(${J})`});
 A.D.forEach((e,i)=>{e.style.transform=`rotate(${J*1.5*Math.sin((window.RT||t)*21+i*1.7+1)}deg) scale(${1+.14*L})`;e.querySelector('.min').style.transform=`scale(${J})`});
 A.pages.slice(1).forEach((g,k)=>g.querySelectorAll('.min').forEach(m=>m.style.transform='scale(0)'));
 [A.w1,A.w2].forEach((w,i)=>{w.querySelector('.min').style.transform=`scale(${J})`;w.querySelector('.lab').style.opacity=1-cl(L*1.6)});
 const lift=P(t,25.85,26.1,out)*(1-P(t,27.1,27.35)),dr=P(t,26.2,26.95);A.w1.style.transform=`rotate(${J*.5*Math.sin((window.RT||t)*19)}deg) scale(${1+.035*P(t,26.75,26.95)*(1-P(t,27.2,27.4))})`;A.w2.style.transform=`translate(${10*Math.sin(dr*3.14)}px,${-200*dr}px) rotate(${J*.5*(1-lift)*Math.sin((window.RT||t)*19+2)}deg) scale(${1+.06*lift})`;A.w2.style.zIndex=5;A.w2.style.filter=lift>.01?`drop-shadow(0 ${16*lift}px ${18*lift}px #0007)`:'none';on(A.w2,1-P(t,27.35,27.5));
 // the stack: after the drop the calendar is on top, later it turns to the weather
 const roll=t<27.35?0:1-P(t,29.0,29.55);A.w1.querySelector('.roll').style.transform=`translateY(${-165*roll}px)`;const sd=A.w1.querySelector('.sd');sd.style.opacity=P(t,27.6,27.9);const rb=0;B.w1.querySelector('.roll').style.transform=`translateY(${-165*rb}px)`;
 [[sd,roll],[B.w1.querySelector('.sd'),rb]].forEach(([d,r])=>{d.children[0].style.opacity=mix(1,.4,r);d.children[1].style.opacity=mix(.4,1,r)});
 B.ic.forEach(e=>{e.style.transform='scale(1.2)';e.querySelector('.lab').style.opacity=0;e.querySelector('.min').style.transform='scale(0)'});B.D.forEach(e=>{e.style.transform='scale(1.14)';e.querySelector('.min').style.transform='scale(0)'});B.w1.querySelector('.min').style.transform='scale(0)';B.w1.querySelector('.lab').style.opacity=0;
 // search pill / page dots
 const swp=(t>.5&&t<3.1)?1:0,dots=Math.max(J,swp);const np=t>23.3?1:5,pd=A.s.querySelector('.pd'),ps=A.s.querySelector('.ps');pd.innerHTML=[...Array(np)].map((_,i)=>`<i style="display:inline-block;width:7px;height:7px;border-radius:50%;margin:0 4px;background:#fff;opacity:${Math.round(pg)==i?1:.42}"></i>`).join('');pd.style.opacity=dots;ps.style.opacity=1-dots;A.s.querySelector('.pill').style.transform=pr(t,10)?'scale(.92)':'';
 A.s.querySelector('.tm').style.opacity=1-J;A.s.querySelector('.st svg').style.opacity=1-J;
 on(ed,J*(1-P(t,20.25,20.5,out)*(1-P(t,23.33,23.65)))*(1-P(t,7.2,7.35)*(1-P(t,7.95,8.1))),.7);on(dn,J,.7);ed.style.filter=pr(t,1)?'brightness(1.4)':'';dn.style.filter=pr(t,5)||pr(t,15)||pr(t,16)?'brightness(1.5)':'';
 const M=P(t,7.22,7.5,back)*(1-P(t,7.98,8.15));on(mn,cl(M),.3);mn.querySelectorAll('.mr')[1].style.background=pr(t,2)?'#0002':'';
 // customize panel
 const U=P(t,8.08,8.55,out)*(1-P(t,10.7,11.05));sh.style.transform=`translateY(${320*(1-U)}px)`;sh.style.visibility=U<.002?'hidden':'visible';const big=t>9.27;sh.querySelector('.szb').style.background=pr(t,3)?'#fff5':'transparent';const q=(c,o)=>{const e=sh.querySelector(c);e.setAttribute('fill',o?'#fff':'none');e.setAttribute('stroke','#fff');e.setAttribute('stroke-width',2)};q('.q1',!big);q('.q2',big);
 // pages overview
 const O=P(t,20.25,20.65,out)*(1-P(t,23.33,23.65));on(ov,O);[A.st,A.s.querySelector('.dock'),A.s.querySelector('.pill')].forEach(e=>e.style.opacity=1-O);TH.forEach((h,i)=>{const o=i?P(t,TAPS[10+i][0]+.05,TAPS[10+i][0]+.25,out):0;h[0].style.opacity=1-.62*o;h[0].style.transform=`scale(${mix(1.35,1,O)*(1-.05*o)})`;h[1].style.opacity=1-o;h[1].style.transform=`scale(${1-.4*o})`});
 // Settings opens out of its icon and closes back into it
 const V=P(t,12.48,12.95,out)*(1-P(t,18.0,18.5));se.style.display=V<.001?'none':'block';if(V>=.001){const s=mix(.155,1,V),x=mix(61-31,0,V),y=mix(527-31,0,V),h=mix(402,874,cl(V*1.15));se.style.transformOrigin='0 0';se.style.transform=`translate(${x}px,${y}px) scale(${s})`;se.style.height=h+'px';se.style.borderRadius=mix(94,55,V)+'px';se.style.opacity=cl(V*6)}
 const sc=P(t,13.15,13.95);lst.style.transform=`translateX(${-110*P(t,14.42,14.85,out)}px) translateY(${-SCR*sc}px)`;r0.style.background=pr(t,7)||(t>14.3&&t<14.8)?'#d9d9de':'';const N=P(t,14.42,14.85,out);s2.style.transform=`translateX(${402*(1-N)}px)`;s2.style.visibility=N<.002?'hidden':'visible';
 const ck=P(t,15.92,16.1,out);s2.querySelector('.k1').style.opacity=1-ck;s2.querySelector('.k2').style.opacity=ck;s2.querySelector('.rb').style.background=pr(t,8)?'#d9d9de':'';
 // finger
 let D=null;for(const k of TAPS){if(t>k[0]-.45&&t<k[0]+k[3]+.4){const i=P(t,k[0]-.45,k[0]-.05,out),o=P(t,k[0]+k[3]+.08,k[0]+k[3]+.35);const d=pr(t,TAPS.indexOf(k))&&t<k[0]+k[3]?1:0;D=[mix(k[1]+26,k[1],i),mix(k[2]+46,k[2],i),i*(1-o),d,k]}}
 if(t>25.4&&t<27.6){const i=P(t,25.4,25.8,out),o=P(t,27.15,27.5);D=[mix(230,205,i)+10*Math.sin(dr*3.14),mix(440,390,i)-200*dr,i*(1-o),t>25.8&&t<27.15?1:0,[25.8,0,0,1.3]]}
 if(t>.45&&t<3.05){const L=[[.5,.95],[1.0,1.45],[1.5,1.95]].find(k=>t<k[1]+.05);if(L){const k=P(t,L[0],L[1]-.1);D=[mix(320,90,k),470,Math.sin(cl((t-L[0]+.03)/(L[1]-L[0]))*3.14),1,[9,0,0,0]]}}
 if(t>17.75&&t<18.5){const k=P(t,17.8,18.2);D=[201,mix(850,560,k),Math.sin(cl((t-17.75)/.6)*3.14),1,[99,0,0,0]]}
 if(D){on(dot,D[2]);dot.style.left=D[0]+'px';dot.style.top=D[1]+'px';dot.style.transform=`scale(${D[3]?.78:1})`;const r=cl((t-D[4][0])/.45);rip.style.left=D[4][1]+'px';rip.style.top=D[4][2]+'px';on(rip,D[4][1]&&t>D[4][0]?1-r:0);rip.style.transform=`scale(${.8+1.3*out(r)})`}else{on(dot,0);on(rip,0)}
 // steps at the top
 [[5,11.7],[11.7,18.65],[18.65,25.25],[25.25,30.1]].forEach((s,i)=>SEG[i].style.width=100*cl((t-s[0])/(s[1]-s[0]))+'%');
 // captions, word by word
 const c=CAPS.findIndex(k=>t>=k[0]&&t<k[1]);if(c!==cur){cur=c;cap.innerHTML='';if(c>=0){let hl=0;CAPS[c][2].split(' ').forEach(w=>{});const parts=CAPS[c][2].match(/#\d|\*[^*]+\*|[^\s*]+/g);parts.forEach(w=>{const e=document.createElement('span');if(w[0]=='#'){e.className='num';e.textContent=w[1]}else if(w[0]=='*'){e.className='wd hl';e.textContent=w.replace(/\*/g,'')}else{e.className='wd';e.textContent=w}cap.append(e,' ')})}}
 if(c>=0){const [a,b]=CAPS[c];const E=[...cap.children],st=Math.min(.13,(b-a)*.4/E.length);E.forEach((e,i)=>{const k=P(t,a+i*st,a+i*st+.24,out);e.style.opacity=k;e.style.transform=`translateY(${26*(1-k)}px) scale(${e.className=='wd'?1:mix(.8,1,k)})`;e.style.filter=k<1?`blur(${9*(1-k)}px)`:'none'});cap.style.opacity=1-P(t,b-.14,b)}
 // end card
 const Z=P(t,34.2,34.75);const v=document.getElementById('view');v.style.opacity=1-Z;v.style.transform=`scale(${1-.08*Z})`;document.getElementById('top').style.opacity=1-Z;const en=document.getElementById('end');en.style.display=Z>0?'block':'none';if(!en.innerHTML)en.innerHTML='<div class=a style="left:0;top:640px;width:1080px;text-align:center;font:600 64px Pop;color:#12140d">Aisi aur tips ke liye</div><div class="a e2" style="left:0;top:760px;width:1080px;text-align:center"><span style="display:inline-block;background:#CAF23E;color:#12140d;border-radius:40px;padding:22px 52px;font:700 104px/120px Pop">FOLLOW</span></div><div class="a e3" style="left:0;top:980px;width:1080px;text-align:center;font:700 74px Pop;color:#12140d">To The Point Tech</div>';[...en.children].forEach((e,i)=>{const k=P(t,34.5+.16*i,34.95+.16*i,back);e.style.opacity=cl(k*1.5);e.style.transform=`translateY(${50*(1-k)}px) scale(${mix(.85,1,k)})`});
};
window.END=END;window.TT=TAPS.map(k=>k[0]);
