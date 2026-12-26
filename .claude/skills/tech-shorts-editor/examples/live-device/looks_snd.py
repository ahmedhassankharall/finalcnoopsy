# python3 snd.py a = premium, b = cinematic
import sys;sys.path.insert(0,'.');from fxlib import *
k=sys.argv[1];start(11.6)
for x in(3.4,5.6): put(x,tap(),.34)
put(4.0,buzz(.12),.10);put(6.6,chime(1),.05)
if k=='a':
    for x in(.1,2.5,5.2,7.0,9.1): put(x,whoosh(.8),.09)
    put(7.02,chime(.8),.05);put(9.6,chime(1.26),.05)
if k=='b':
    t=np.arange(int(1.4*SR))/SR;boom=np.sin(2*np.pi*(38+46*np.exp(-t*7))*t)*np.exp(-t*3.2)
    for x,g in((.1,.5),(2.65,.45),(5.3,.45),(7.0,.75),(9.1,.55)): put(x,boom,g);put(max(0,x-.35),whoosh(.7),.16)
    r=np.arange(int(1.2*SR))/SR;put(5.8,R.standard_normal(len(r))*(r/1.2)**3*.5*np.sin(2*np.pi*90*r),.16)
save()
