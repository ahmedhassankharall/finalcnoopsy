// human pace: stretches the time between touches (finger comes calmly, page opens, the viewer can read, next touch). Loaded after time.js. PACE=0 in time.js switches it off (videos cut to a voice).
// clicks that are measured from the page (let CL): measured once, when the fonts are there and nothing is hidden yet
(()=>{let late=0;if(typeof TAPS=='undefined')try{if(!CL)late=1}catch(e){}
const go=()=>{const on=typeof PACE=='undefined'?1:PACE,T0=window.END,E=(typeof TAPS!='undefined'?TAPS:typeof CL!='undefined'?CL:[]).map(k=>[k[0],typeof k[3]=='number'&&k[3]<4?k[3]:.12]).sort((a,b)=>a[0]-b[0]);
const inner=window.draw;if(!on||!E.length){window.ptime=t=>t;return}
const D=1/240,N=Math.round(T0/D),r=new Float64Array(N).fill(1/1.18);const set=(a,b,v)=>{for(let i=Math.max(0,Math.round(a/D));i<Math.min(N,Math.round(b/D));i++)r[i]=v};
E.forEach((e,i)=>{const a=e[0]+e[1],b=i<E.length-1?E[i+1][0]:T0-4.2,g=b-a;set(e[0],a,e[1]>.5?.92:.62);if(i==E.length-1){set(a,b,.8);return}
 const bf=Math.min(.45,g*.42),af=Math.min(.5,g-bf),m=g-af-bf,need=Math.max(g<.62?1.05:g<.95?1.5:1.75,g*1.4);set(a,a+af,.74);set(b-bf,b,.56);const rest=need-af/.74-bf/.56;if(m>.12)set(a+af,b-bf,Math.min(.85,m/Math.max(rest,.01)));else if(rest>0){const w=.1,c=a+af;set(c-w/2,c+w/2,w/(rest+w/.65))}});
set(E[0][0]-.45,E[0][0],.56);
// soft changes of speed
const c=[0];for(let i=0;i<N;i++)c.push(c[i]+1/r[i]);const w=22,q=new Float64Array(N);for(let i=0;i<N;i++){const a=Math.max(0,i-w),b=Math.min(N,i+w+1);q[i]=(c[b]-c[a])/(b-a)}
const M=[0];for(let i=0;i<N;i++)M.push(M[i]+q[i]*D);const at=t=>{const x=Math.max(0,Math.min(N-1e-6,t/D)),i=Math.floor(x);return M[i]+(M[i+1]-M[i])*(x-i)};
const inv=R=>{if(R>=M[N])return T0;let a=0,b=N;while(b-a>1){const m=(a+b)>>1;M[m]<=R?a=m:b=m}return(a+(R-M[a])/(M[b]-M[a]))*D};
window.ptime=at;window.END=Math.round(at(T0)*10)/10;window.draw=R=>{window.RT=R;inner(inv(R))}};
if(late)document.fonts.ready.then(()=>{window.draw(0);go()});else go()})();
