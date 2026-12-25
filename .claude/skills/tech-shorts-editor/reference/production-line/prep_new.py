# prep_new.py NAME : p/NAME_n = the video with the new cut list; p/NAME_m = only the new frames (with a little before and after) for the cut-out
import sys, os, json, shutil
S='/tmp/claude-0/s/400345259901/scratchpad/p/'; d=sys.argv[1]; A,N,M=S+d,S+d+'_n',S+d+'_m'; F=lambda q:[[round(a*30)/30,round(b*30)/30] for a,b in q]
old,new=F(json.load(open(A+'/segs.json'))),F(json.load(open(A+'/segs_new.json')))
for T in (N,M):
    os.makedirs(T,exist_ok=True)
    for f in ('common.py','real.py','matte.json','grade.json','bgplate.npz'):
        if os.path.exists(A+'/'+f): shutil.copy(A+'/'+f,T+'/'+f)
    for f in ('a','raw.mp4'):
        if not os.path.lexists(T+'/'+f): os.symlink(os.path.realpath(A+'/'+f),T+'/'+f)
shutil.copy(A+'/scenes.py',N+'/scenes.py'); json.dump(new,open(N+'/segs.json','w'))
inold=lambda r: any(a-1e-6<=r<b-1e-6 for a,b in old); miss=[]
for a,b in new:
    for i in range(round(a*30),round(b*30)):
        if not inold(i/30): miss.append(i)
R=[]
for i in miss:
    if R and i-R[-1][1]<=1: R[-1][1]=i
    else: R.append([i,i])
P=[]
for a,b in R:
    a,b=a-14,b+4
    if P and a<=P[-1][1]+2: P[-1][1]=b
    else: P.append([a,b])
json.dump([[a/30,(b+1)/30] for a,b in P],open(M+'/segs.json','w')); s=open(A+'/scenes.py').read().split('SCENES')[0]
open(M+'/scenes.py','w').write(s+f'SCENES = [scene({P[0][0]/30:.4f}, "stage", "dark", [])]\n'); print(d,len(miss),'new frames in',len(R),'places; cut-out of',sum(b-a+1 for a,b in P),'frames')
