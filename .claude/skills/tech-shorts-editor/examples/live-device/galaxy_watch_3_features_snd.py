import sys;sys.path.insert(0,'.');from fxlib import *
start(35.2)
for x in(6.7,8.1,9.1,10.5,18.0,24.65,25.6,26.75): put(x,tap(),.3)
for x in(19.2,19.75): put(x,tap(420),.3)
put(20.95,click(),.5);put(22.4,click(),.35)
for x in(2.2,5.2,7.0,9.3,11.0,13.8,14.2,16.35,18.2,20.4,22.9,23.6,25.75,27.6,30.1,32.55): put(x,whoosh(.55),.12)
for x in(11.5,12.25,13.0): put(x,ringtone(.75),.16);put(x,buzz(.35),.10)
for x,f in((18.45,.9),(22.45,1.12),(26.9,1.19)): put(x,chime(f),.05)
save()
