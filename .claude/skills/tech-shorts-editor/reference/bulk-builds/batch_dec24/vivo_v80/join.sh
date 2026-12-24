# joined recording: 0-56.2 s = clip 4 from 248.0, after that clip 1 from 0
S=/tmp/claude-0/s/400345259901/scratchpad
ffmpeg -y -v error -ss 248 -i $S/v4/raw.mp4 -t 56.2 -vf "fps=30,setsar=1" -af "aresample=48000,apad" -c:v libx264 -crf 10 -preset veryfast -threads 1 -pix_fmt yuv420p -c:a aac -b:a 256k -ac 1 -t 56.2 j1.mp4
ffmpeg -y -v error -i $S/v1/raw.mp4 -t 82 -vf "fps=30,setsar=1" -af "aresample=48000" -c:v libx264 -crf 10 -preset veryfast -threads 1 -pix_fmt yuv420p -c:a aac -b:a 256k -ac 1 j2.mp4
ffmpeg -y -v error -i j1.mp4 -i j2.mp4 -filter_complex "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -crf 11 -preset veryfast -threads 2 -pix_fmt yuv420p -c:a aac -b:a 256k join.mp4 && rm -f j1.mp4 j2.mp4; ffprobe -v error -show_entries format=duration -of csv=p=0 join.mp4
