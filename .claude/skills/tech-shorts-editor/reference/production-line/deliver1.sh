# deliver1.sh DIR FILE NICE : one finished video -> deliverables/FILE_1080p.mp4 and the 720p copy send/final/NICE_720p.mp4
S=/tmp/claude-0/s/400345259901/scratchpad; D=/home/user/finalcnoopsy/deliverables; mkdir -p $S/send/final; f=$S/p/$1/final.mp4; cmp -s $f $D/$2_1080p.mp4 || cp $f $D/$2_1080p.mp4
ffmpeg -y -v error -i $f -vf scale=720:-2:flags=lanczos -c:v libx264 -crf 21 -preset fast -maxrate 3500k -bufsize 7000k -threads 3 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart $S/send/final/$3_720p.mp4
cmp -s $f $D/$2_1080p.mp4 && echo "$1: 1080p $(( $(stat -c %s $f)/1000 )) kB identical, 720p $(( $(stat -c %s $S/send/final/$3_720p.mp4)/1000 )) kB, $(ffprobe -v error -show_entries format=duration -of csv=p=0 $S/send/final/$3_720p.mp4) s"
