# fincheck.sh DIR t1..t5 : finished file: format, loudness, one picture per second, five full frames
S=/tmp/claude-0/s/400345259901/scratchpad; d=$1; shift; f=$S/p/$d/final.mp4; ffprobe -v error -show_entries stream=codec_name,width,height,pix_fmt,r_frame_rate -show_entries format=duration,size -of csv=p=0 $f | tr '\n' ' '; ffmpeg -nostats -i $f -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2 | tr '\n' ' '; echo
rm -rf $S/cg/sec_$d; mkdir -p $S/cg/sec_$d; ffmpeg -y -v error -i $f -vf "fps=1,scale=274:-2" $S/cg/sec_$d/%02d.png & bash $S/full5.sh $d fc_$d "$@" 2>/dev/null; wait
python3 - $d <<'P'
import glob,sys;from PIL import Image
S='/tmp/claude-0/s/400345259901/scratchpad/cg/';d=sys.argv[1];F=sorted(glob.glob(S+f'sec_{d}/*.png'));m=[Image.open(f).convert('RGB') for f in F];w,h=m[0].size;c=14
for k in range(0,len(m),28):
    q=m[k:k+28];O=Image.new('RGB',(c*(w+3),-(-len(q)//c)*(h+3)),'#555');[O.paste(v,(i%c*(w+3),i//c*(h+3))) for i,v in enumerate(q)];O.save(S+f'fs_{d}_{k//28+1}.jpg',quality=90)
P
