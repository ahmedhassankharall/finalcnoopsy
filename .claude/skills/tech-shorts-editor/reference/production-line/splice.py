# splice.py NAME : cut-out of the new version (p/NAME_n) = old frames of p/NAME + new frames of p/NAME_m, then a proof: every frame is compared with the new recording
import sys, os, json, subprocess, numpy as np
sys.path.insert(0,'/home/user/finalcnoopsy/.claude/skills/tech-shorts-editor/scripts'); S='/tmp/claude-0/s/400345259901/scratchpad/p/'; d=sys.argv[1]; A,N,M=S+d,S+d+'_n',S+d+'_m'; W,H=1080,1440; F=lambda f:[(round(a*30),round(b*30)) for a,b in json.load(open(f+'/segs.json'))]
def table(q): o={};k=0;L=[]
def index(q):
    o={}; k=0
    for a,b in q:
        for r in range(a,b): o[r]=k; k+=1
    return o,k
io,no=index(F(A)); im,nm=index(F(M)); new=F(N); order=[r for a,b in new for r in range(a,b)]; needo=json.load(open(A+'/matte_need.json')); needm=json.load(open(M+'/matte_need.json')); assert len(needo)==no and len(needm)==nm,(len(needo),no,len(needm),nm)
src=[('o',io[r]) if r in io else ('m',im[r]) for r in order]; n=len(src); print(d,'new',n,'frames:',sum(1 for s in src if s[0]=='o'),'old,',sum(1 for s in src if s[0]=='m'),'new')
os.chdir(N); sys.argv=['short.py']; import short as s
want=s.needed(n); have=np.array([bool(needo[i]) if t=='o' else bool(needm[i]) for t,i in src]); lack=np.where(want&~have)[0]; print('needed',int(want.sum()),'missing',lack.tolist()[:20])
for f,pf,c in (('matte_a.mp4','gray',1),('matte_fg.mp4','rgb24',3)):
    mini=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',M+'/'+f,'-f','rawvideo','-pix_fmt',pf,'-'],capture_output=True).stdout,np.uint8).reshape(nm,-1); old=subprocess.Popen(['ffmpeg','-v','error','-i',A+'/'+f,'-f','rawvideo','-pix_fmt',pf,'-'],stdout=subprocess.PIPE,bufsize=1<<24); enc=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt',pf,'-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','9','-preset','veryfast','-g','15','-pix_fmt','yuv444p',N+'/'+f],stdin=subprocess.PIPE); pos=-1; b=None
    for t,i in src:
        if t=='m': enc.stdin.write(mini[i].tobytes()); continue
        assert i>pos-1
        while pos<i: b=old.stdout.read(W*H*c); pos+=1
        enc.stdin.write(b)
    enc.stdin.close(); assert enc.wait()==0; old.kill()
json.dump([int(v) for v in (want|have)],open('matte_need.json','w')); po=json.load(open(A+'/pos.json')); qo=F(A); json.dump([po[max(range(len(qo)),key=lambda j: min(b,qo[j][1])-max(a,qo[j][0]))] for a,b in new],open('pos.json','w'))
def small(f,pf): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','scale=135:180:flags=area','-f','rawvideo','-pix_fmt',pf,'-'],capture_output=True).stdout,np.uint8).reshape(-1,180,135).astype(np.float32)
R,G,Q=small('head.mp4','gray'),small('matte_fg.mp4','gray'),small('matte_a.mp4','gray'); assert len(R)==len(G)==len(Q)==n,(len(R),len(G),len(Q),n); bad=[]
for k in range(n):
    if not have[k]: continue
    m=Q[k]>250
    if m.sum()<800: continue
    g=G[k][m]; g=(g-g.mean())/g.std(); v={j:float((g*((R[k+j][m]-R[k+j][m].mean())/max(R[k+j][m].std(),1))).mean()) for j in (-1,0,1) if 0<=k+j<n}
    if max(v.values())-v[0]>.004 or v[0]<.9: bad.append((k,src[k][0],round(v[0],3),max(v,key=v.get)))
print('proof: frames that do not fit the recording:',len(bad),bad[:12])
