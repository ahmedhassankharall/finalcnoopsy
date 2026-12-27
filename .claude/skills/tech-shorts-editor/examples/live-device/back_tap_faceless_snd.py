import sys;sys.path.insert(0,'.');from fxlib import *
k=sys.argv[1];start(23.8)
t=np.arange(int(1.1*SR))/SR;boom=np.sin(2*np.pi*(40+44*np.exp(-t*8))*t)*np.exp(-t*4)
for x in(10.1,11.55,13.1,14.9,16.95): put(x,tap(),.24)
for x in(6.15,6.55): put(x,tap(520),.7);put(x,buzz(.09),.10)
for x in(3.3,8.95,17.32,21.18): put(x,whoosh(.6),.17)
for x in(10.15,11.6,13.15,14.95): put(x,whoosh(.4),.06)
for i in range(3): put(7.55+.21*i,tap(1050+180*i),.22)
for x in(18.3,19.62): put(x,whoosh(.45),.12);put(x+.18,tap(700),.25)
put(19.02,click(),.5);put(19.06,click(),.35)
if k=='a':
    for x in(18.5,18.75,19.85,20.05,20.25): put(x,tap(520),.45)
    put(20.5,click(),.5);put(17.0,chime(1),.04);put(21.5,chime(1.26),.045)
if k=='b':
    for x in(.12,2.7,7.42,21.32): put(x,boom,.34)
    for x in(.05,.2,2.75,3.62,3.75,5.8,5.93,7.45,7.6,21.4): put(x,whoosh(.28),.07)
    put(17.0,chime(1),.04);put(20.5,click(),.4)
save()
