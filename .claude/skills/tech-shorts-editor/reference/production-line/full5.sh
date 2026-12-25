# full5.sh DIR OUT t1 t2 ..: full frames of the finished video side by side (600 px wide)
S=/tmp/claude-0/s/400345259901/scratchpad; d=$1; o=$2; shift 2; rm -rf $S/cg/ff_$o; mkdir -p $S/cg/ff_$o; i=0
for t in "$@"; do i=$((i+1)); ffmpeg -y -v error -ss $t -i $S/p/$d/final.mp4 -frames:v 1 -vf scale=600:-2:flags=lanczos $S/cg/ff_$o/$(printf %02d $i).png & done; wait
python3 -c "
import glob;from PIL import Image
F=sorted(glob.glob('$S/cg/ff_$o/*.png'));o=Image.new('RGB',(len(F)*608,1067),'#777');[o.paste(Image.open(f),(i*608,0)) for i,f in enumerate(F)];o.save('$S/cg/$o.jpg',quality=93)"
