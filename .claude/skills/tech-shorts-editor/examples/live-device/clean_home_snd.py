import numpy as np,soundfile as sf,re,subprocess
SR=48000;import json;_P=json.load(open('pace.json'));T=_P['end'];n=int(T*SR);o=np.zeros(n);R=np.random.default_rng(3)
from scipy.signal import butter,sosfilt
def put(t,x,g):
    t=float(np.interp(t,[a for a,_ in _P['m']],[b for _,b in _P['m']]));i=int(t*SR);x=x[:max(0,n-i)];o[i:i+len(x)]+=g*x
def tap(f=1500):
    t=np.arange(int(.06*SR))/SR;return np.sin(2*np.pi*f*t*(1-1.2*t))*np.exp(-t*110)+.35*np.sin(2*np.pi*240*t)*np.exp(-t*60)
def wh(d=.55,up=1):
    m=int(d*SR);x=R.standard_normal(m);e=np.sin(np.linspace(0,np.pi,m))**2;y=np.zeros(m);k=12
    for j in range(k):
        s=slice(j*m//k,(j+1)*m//k);c=350+1500*np.sin(np.pi*(j+.5)/k);y+=sosfilt(butter(2,[c*.6,c*1.5],'band',fs=SR,output='sos'),x)*np.interp(np.arange(m),[(j-1)*m/k,j*m/k,(j+1)*m/k,(j+2)*m/k],[0,1,1,0])
    return y*e
t=open('time.js').read();TP=[5.45,7.15,7.85,9.2,10.65,11.2,12.35,14.3,15.85,19.05,20.15,21.35,21.75,22.15,22.55,23.25,28.0]
assert all(f'[{x},' in t for x in TP)
for x in TP: put(x,tap(),.30)
for x in (.55,1.05,1.55,2.45,13.2,17.9,29.0): put(x,wh(.38),.10)
for x in (4.5,6.5,8.05,9.45,17.3,23.3,25.4,29.9,34.15): put(x,wh(.7),.17)
q=np.arange(int(.22*SR))/SR;put(27.15,np.sin(2*np.pi*(150-160*q)*q)*np.exp(-q*22),.55)
for x,f in((9.35,1),(16.0,1.12),(23.4,1.25),(27.35,1.4)):
    q=np.arange(int(.6*SR))/SR;put(x,sum(np.sin(2*np.pi*f*h*q)*np.exp(-q*9) for h in(660,990,1320)),.045)
sf.write('fx.wav',o,SR)
