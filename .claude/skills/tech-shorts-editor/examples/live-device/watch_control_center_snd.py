import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
SR=48000;import json;_P=json.load(open('pace.json'));T=_P['end'];n=int(T*SR);o=np.zeros(n);R=np.random.default_rng(3)
def put(t,x,g):
    t=float(np.interp(t,[a for a,_ in _P['m']],[b for _,b in _P['m']]));i=int(t*SR);x=x[:max(0,n-i)];o[i:i+len(x)]+=g*x
def tap(f=1500): t=np.arange(int(.06*SR))/SR;return np.sin(2*np.pi*f*t*(1-1.2*t))*np.exp(-t*110)+.35*np.sin(2*np.pi*240*t)*np.exp(-t*60)
def clk(): t=np.arange(int(.05*SR))/SR;return (np.sin(2*np.pi*900*t)+.8*np.sin(2*np.pi*310*t))*np.exp(-t*140)
def wh(d=.6):
    m=int(d*SR);x=R.standard_normal(m);y=np.zeros(m);k=12
    for j in range(k):
        c=350+1500*np.sin(np.pi*(j+.5)/k);y+=sosfilt(butter(2,[c*.6,c*1.5],'band',fs=SR,output='sos'),x)*np.interp(np.arange(m),[(j-1)*m/k,j*m/k,(j+1)*m/k,(j+2)*m/k],[0,1,1,0])
    return y*np.sin(np.linspace(0,np.pi,m))**2
def ping():
    t=np.arange(int(.62*SR))/SR;return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,a,d in((1180,1,7),(2360,.35,11),(3540,.12,16)))
for x in(4.15,21.25,16.95): put(x,clk(),.5)
for x in(7.25,10.75,15.05,22.95,24.75,26.0): put(x,tap(),.32)
for x in(2.8,4.35,6.0,8.0,13.0,15.4,18.5,20.9,21.45,23.1,24.9,26.8,30.8): put(x,wh(),.13)
for x in(8.5,8.95,9.4,10.95,11.4,11.85): put(x,ping(),.26)
for i in range(9):   # the watch pushes the water out with short deep tones
    q=np.arange(int(.17*SR))/SR;put(18.45+i*.2,np.sin(2*np.pi*(175+12*(i%3))*q)*np.sin(np.pi*q/.17)**.5,.42)
for i in range(14): q=np.arange(int(.05*SR))/SR;put(18.6+i*.11,np.sin(2*np.pi*(900+R.uniform(0,900))*q*(1+6*q))*np.exp(-q*60),.05)
q=np.arange(int(.6*SR))/SR
for x,f in((18.4,1),(26.1,1.12)): put(x,sum(np.sin(2*np.pi*f*h*q)*np.exp(-q*9) for h in(660,990,1320)),.045)
sf.write('fx.wav',o,SR)
