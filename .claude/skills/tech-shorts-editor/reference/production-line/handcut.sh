# handcut.sh DIR.. : hand-drawn repairs of single frames (handcut/DIR.json, made with recgrid.py) in videos that are already rendered: change the cut-out, render only the changed parts, final checks
S=/tmp/claude-0/s/400345259901/scratchpad; K=/home/user/finalcnoopsy/.claude/skills/tech-shorts-editor/scripts; export RVM_MODEL=$S/job/m/rvm.onnx PERSON_MODEL=$S/job/m/mc.tflite FACE_MODEL=$S/job/fp/resnet34.onnx
for d in "$@"; do cd $S/p/$d; [ -z "$KEEP" ] && [ -f $K/../reference/production-line/handcut/$d.json ] && cp $K/../reference/production-line/handcut/$d.json handcut.json; python3 -W ignore $K/handcut.py . 2>&1 | grep -v "INFO\|WARN"; [ -f holes.json ] || { echo "$d: not changed"; continue; }
P=$(python3 -W ignore - <<'P' 2>/dev/null
import sys, json; sys.argv=['short.py']; sys.path.insert(0,'/home/user/finalcnoopsy/.claude/skills/tech-shorts-editor/scripts'); import short as s
F=s.Film(); n=round(F.total*30); b=[n*k//12 for k in range(13)]; print(*sorted({k for i in json.load(open('holes.json')) for k in range(12) if b[k]<=i+1 and b[k+1]>i-1}))
P
); echo "$d: frames $(tr -d ' ' < holes.json | cut -c1-120) parts $P"; python3 -W ignore $K/short.py render final_o.mp4 $P 2>&1 | grep -i "error\|traceback"; [ -s final_o.mp4 ] && mv final_o.mp4 final.mp4; T=$(sed -n 's/^hands at //p' $S/cg/auto_$d.txt); bash $S/fincheck.sh $d $T; python3 -I $K/cutsync.py $S/p/$d; python3 -I $K/empty_check.py $S/p/$d; mv holes.json handcut_done.json; done; date
