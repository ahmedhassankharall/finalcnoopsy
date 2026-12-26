# sounds for the live device videos: from fxlib import *; put(t, tap(), .3) ..; save()
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
import json,os
SR=48000
_P=json.load(open('pace.json')) if os.path.exists('pace.json') else None  # node stills.cjs - > pace.json
def at(t): return float(np.interp(t,[a for a,_ in _P['m']],[b for _,b in _P['m']])) if _P else t
R=np.random.default_rng(3);o=None
def start(T):
    global o;o=np.zeros(int((_P['end'] if _P else T)*SR))
def put(t,x,g):
    i=int(at(t)*SR);x=x[:max(0,len(o)-i)];o[i:i+len(x)]+=g*x
def tap(f=1500): t=np.arange(int(.06*SR))/SR;return np.sin(2*np.pi*f*t*(1-1.2*t))*np.exp(-t*110)+.35*np.sin(2*np.pi*240*t)*np.exp(-t*60)
def click(): t=np.arange(int(.05*SR))/SR;return (np.sin(2*np.pi*900*t)+.8*np.sin(2*np.pi*310*t))*np.exp(-t*140)
def mouse(): t=np.arange(int(.075*SR))/SR;n=R.standard_normal(len(t));return .55*n*np.exp(-t*420)+np.sin(2*np.pi*2100*t)*np.exp(-t*260)+np.roll(.32*n*np.exp(-t*420)+.5*np.sin(2*np.pi*1700*t)*np.exp(-t*260),int(.045*SR))
def whoosh(d=.6):
    m=int(d*SR);x=R.standard_normal(m);y=np.zeros(m);k=12
    for j in range(k):
        c=350+1500*np.sin(np.pi*(j+.5)/k);y+=sosfilt(butter(2,[c*.6,c*1.5],'band',fs=SR,output='sos'),x)*np.interp(np.arange(m),[(j-1)*m/k,j*m/k,(j+1)*m/k,(j+2)*m/k],[0,1,1,0])
    return y*np.sin(np.linspace(0,np.pi,m))**2
def chime(f=1): q=np.arange(int(.6*SR))/SR;return sum(np.sin(2*np.pi*f*h*q)*np.exp(-q*9) for h in(660,990,1320))
def ping(): t=np.arange(int(.62*SR))/SR;return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,a,d in((1180,1,7),(2360,.35,11),(3540,.12,16)))
def buzz(d=.45): q=np.arange(int(d*SR))/SR;return np.sign(np.sin(2*np.pi*155*q))*.35*np.sin(np.pi*q/d)**.4+np.sin(2*np.pi*78*q)*np.sin(np.pi*q/d)**.4
def tick(): return tap(2300)*.6
def ringtone(d=1.6):
    y=np.zeros(int(d*SR))
    for i,f in enumerate((784,988,1175,1568,1175,988)*2):
        a=int(i*.13*SR);q=np.arange(int(.3*SR))/SR;x=(np.sin(2*np.pi*f*q)+.4*np.sin(4*np.pi*f*q))*np.exp(-q*11);x=x[:max(0,len(y)-a)];y[a:a+len(x)]+=x
    return y
def save(): sf.write('fx.wav',o,SR)
