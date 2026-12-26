import sys,re;sys.path.insert(0,'.');from fxlib import *
start(40.2)
t=open('time.js').read();a=t[t.index('CL=[['):t.index(']]};')]
C=[float(x) for x in re.findall(r'\[(\d+\.\d+),',a) if 2.5<float(x)<34]; print(len(C),'clicks',C)
for x in C: put(x,mouse(),.42)
for x in(.4,2.5,3.9,8.6,9.2,11.2,17.2,27.1,28.7,33.4,35.6,37.5): put(x,whoosh(.55),.13)
for i in range(3): q=np.arange(int(.35*SR))/SR;put(.38+.35*i,(np.sin(2*np.pi*880*q)+.6*np.sin(2*np.pi*1320*q))*np.exp(-q*14),.10)
for x,f in((9.6,1),(16.95,1.06),(22.4,1.12),(27.4,1.19),(33.9,1.26)): put(x,chime(f),.045)
save()
