import sys;sys.path.insert(0,'.');from fxlib import *
start(33)
put(.05,whoosh(.6),.12)
for x in(2.72,14.97,19.67,23.57,28.57): put(x,whoosh(.45),.16)
for x in(4.3,7.65,9.65,16.75,18.65,25.65,27.05): put(x,tap(),.3)
put(4.35,whoosh(.45),.09);put(5.5,whoosh(.7),.06);put(7.72,whoosh(.35),.07);put(9.78,click(),.35);put(11.0,whoosh(1.4),.18);put(12.62,click(),.5);put(12.64,tap(420),.35)
put(16.8,whoosh(.4),.1);put(18.7,buzz(.12),.12);put(21.5,click(),.4);put(21.52,tap(420),.3);put(27.12,whoosh(.4),.09)
for i in range(20): put(23.75+.08*i,tick(),.10)
put(9.9,chime(1),.04);put(29.0,chime(1.26),.045);save()
