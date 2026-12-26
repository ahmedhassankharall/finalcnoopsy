// shared: time, phone in space, words
['bg','top','cap','end'].forEach(i=>document.getElementById(i).style.display='none');const VW=document.getElementById('view');VW.style.cssText='left:0;top:0;width:1080px;height:1920px;-webkit-mask-image:none;perspective:2800px;perspective-origin:540px 960px;z-index:5';cam.style.transformStyle='preserve-3d';
const RAW=window.draw,LEN=11.6;const inner=R=>R<2.6?4.95:Math.min(13.4,R+4.4);
const st2=document.createElement('style');st2.textContent=`@font-face{font-family:IT;font-weight:600;src:url(fonts/InterTight-SemiBold.ttf)}@font-face{font-family:IT;font-weight:500;src:url(fonts/InterTight-Medium.ttf)}@font-face{font-family:Anton;src:url(fonts/Anton-Regular.ttf)}@font-face{font-family:Arch;font-stretch:125%;font-weight:800;src:url(fonts/Archivo-Expanded-ExtraBold.ttf)}`;document.head.append(st2);
const add=(h,z=1)=>{const e=$(h);e.style.zIndex=z;document.body.append(e);return e};
const key=(K,R)=>{let i=0;while(i<K.length-2&&R>K[i+1][0])i++;const a=K[i],b=K[i+1],k=io(cl((R-a[0])/(b[0]-a[0])));return a.slice(1).map((v,j)=>mix(v,b[j+1],k))};
// [time, point on the phone x,y, place on the picture X,Y, zoom, tilt x,y,z]
const shot=(K,R)=>{const [px,py,X,Y,z,rx,ry,rz]=key(K,R);cam.style.transformOrigin='0 0';cam.style.transform=`translate3d(${X}px,${Y}px,0) rotateX(${rx}deg) rotateY(${ry}deg) rotateZ(${rz}deg) scale(${z}) translate(${-px}px,${-py}px)`};
// lines of words, each word its own span
const say=(css,lines,z=8)=>{const e=add(`<div class=a style="${css}">${lines.map(l=>`<div class=ln>${l.split(' ').map(w=>`<span class=lw style="display:inline-block;${w[0]=='*'?'--h:1':''}" ${w[0]=='*'?'data-h=1':''}>${w.replace(/[*]/g,'').replace(/_/g,' ')}</span>`).join(' ')}</div>`).join('')}</div>`,z);e.ws=[...e.querySelectorAll('.lw')];return e};
const vis=(e,k)=>{e.style.opacity=k;e.style.display=k<.003?'none':''};
