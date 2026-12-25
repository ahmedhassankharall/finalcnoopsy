#!/bin/bash
# helper_setup.sh d1 d2 .. : an extra cloud session: programs, models, recordings (list in $S/recordings.txt), video folders; then `cut` and `plate`. Log: $S/setup.txt, ends with "SETUP DONE". Can be started again.
S=/tmp/claude-0/s/400345259901/scratchpad; REPO=/home/user/finalcnoopsy; L=$REPO/.claude/skills/tech-shorts-editor; R=$L/reference; P=$R/production-line; mkdir -p $S/{t5,q,cg,p,job/m,job/fp}; exec >> $S/setup.txt 2>&1; date
command -v ffmpeg >/dev/null || { apt-get update -q; apt-get install -y -q ffmpeg; }
pip install -q --break-system-packages gdown numpy pillow opencv-python-headless onnxruntime ai-edge-litert faster-whisper || pip install -q gdown numpy pillow opencv-python-headless onnxruntime ai-edge-litert faster-whisper
cp $P/*.sh $S/; cp $P/*.py $S/t5/
get(){ [ -s $1 ] && [ $(stat -c %s $1) = $3 ] || curl -sL -m 300 -o $1 $2; [ "$(stat -c %s $1)" = $3 ] && echo "$1 ok" || echo "$1 SIZE DIFFERS"; }
get $S/job/m/rvm.onnx https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_mobilenetv3_fp32.onnx 14975696
get $S/job/m/mc.tflite https://storage.googleapis.com/mediapipe-models/image_segmenter/selfie_multiclass_256x256/float32/latest/selfie_multiclass_256x256.tflite 16371837
get $S/job/fp/resnet34.onnx https://github.com/yakhyo/face-parsing/releases/download/weights/resnet34.onnx 93632554
declare -A ID SZ; while read -r v id size; do [ -n "$id" ] && ID[$v]=$id SZ[$v]=$size; done < $S/recordings.txt          # private list from the task text of the session (recording, file id, size); never put it into the project, which is public
export RVM_MODEL=$S/job/m/rvm.onnx PERSON_MODEL=$S/job/m/mc.tflite FACE_MODEL=$S/job/fp/resnet34.onnx
for d in "$@"; do read -r _ f v o < <(grep "^$d " $P/names.txt); [ -n "$v" ] || { echo "$d UNKNOWN"; continue; }; mkdir -p $S/$v; [ "$(stat -c %s $S/$v/raw.mp4 2>/dev/null)" = ${SZ[$v]} ] || python3 -m gdown "${ID[$v]}" -O $S/$v/raw.mp4 -q; [ "$(stat -c %s $S/$v/raw.mp4)" = ${SZ[$v]} ] || { echo "$d RECORDING FAILED"; continue; }
[ -f $S/q/$d.ready ] && continue; mkdir -p $S/p/$d; cp -r $R/bulk-builds/$f/{scenes.py,common.py,segs.json,grade.json,matte.json,a} $S/p/$d/; cp $R/bulk-builds/$f/words.json $S/p/$d/ 2>/dev/null; [ -f $R/bulk-builds/$f/real.py ] && cp $R/bulk-builds/$f/real.py $S/p/$d/; ln -sf ../../$v/raw.mp4 $S/p/$d/raw.mp4; cd $S/p/$d; for c in cut plate; do python3 -W ignore $L/scripts/short.py $c 2>&1 | grep -i "error\|traceback"; done
[ -f $R/bulk-builds/$f/words.json ] && cp $R/bulk-builds/$f/words.json $S/p/$d/; [ $d = hpower ] && python3 $P/soft_end.py $S/p/$d; [ -s head.mp4 ] && [ -s voice.wav ] && [ -s bgplate.npz ] && touch $S/q/$d.ready; echo "$d head $(ffprobe -v error -show_entries format=duration -of csv=p=0 head.mp4) $(ls $S/q/$d.ready)"; done
date; echo "SETUP DONE"
