# python3 stand.py OUTPREFIX t1 t2 .. (in a video folder): the speaker cut out at these times (seconds of head.mp4), as in the finished video
import sys;sys.path.insert(0,'/home/user/finalcnoopsy/.claude/skills/tech-shorts-editor/scripts');O,Ts=sys.argv[1],sys.argv[2:];sys.argv=['short.py']
import short as s
for i,t in enumerate(Ts):m,ty,cx=s.quick(float(t));m.save(f'{O}_{i+1}.png');print(O[-12:],t,ty,round(cx),flush=True)
