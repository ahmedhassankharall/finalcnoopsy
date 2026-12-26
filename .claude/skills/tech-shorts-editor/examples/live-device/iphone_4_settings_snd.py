import sys;sys.path.insert(0,'.');from fxlib import *
start(37.6)
for x in(5.2,6.85,7.8,8.85,10.35,14.3,15.4,22.7,23.4,24.1,25.05,28.8,30.1): put(x,tap(),.3)
for x in(5.3,5.9,8.0,10.9,13.45,17.4,20.8,21.95,25.8,28.0,31.3,34.95): put(x,whoosh(.55),.13)
for i in range(4): put(16.5+.2*i,tick(),.3)
for x in(21.1,21.45,26.15,26.7,27.25): put(x,buzz(.3),.13)
put(21.1,ringtone(.75),.10);put(26.0,ringtone(1.6),.13)
for x,f in((11.8,1),(19.2,1.12),(30.2,1.25)): put(x,chime(f),.045)
save()
