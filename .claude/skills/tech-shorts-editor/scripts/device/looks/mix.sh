# mix.sh MOOD SECONDS (in the video folder, with voice.wav, fx.wav, part0-3.mp4): voice, music that steps back under it, effects, -14 LUFS -> sample.mp4, s2.jpg
H=$(cd "$(dirname "$0")" && pwd); T=$2; python3 $H/../../music2.py mus.wav $T $1 >/dev/null; for i in 0 1 2 3; do echo "file part$i.mp4"; done > l.txt
ffmpeg -y -v error -i voice.wav -i mus.wav -i fx.wav -filter_complex "[0]loudnorm=I=-16:TP=-2:LRA=9,aresample=48000,asplit[v][k];[1]volume=-9dB,afade=t=out:st=$(python3 -c "print($T-1.4)"):d=1.4[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=320[m];[v][m][2]amix=3:normalize=0[a]" -map "[a]" -ar 48000 mix.wav
L=$(ffmpeg -hide_banner -nostats -i mix.wav -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1 | awk '{print $2}')
ffmpeg -y -v error -f concat -i l.txt -i mix.wav -af "volume=$(python3 -c "print(-14-($L))")dB,alimiter=limit=0.70:level=0" -map 0:v -map 1:a -c:v libx264 -crf 17 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t $T sample.mp4
ffprobe -v error -show_entries stream=width,height,nb_frames:format=duration -of csv=p=0 sample.mp4; ffmpeg -hide_banner -nostats -i sample.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E '^ +(I|Peak):' | tail -2
ffmpeg -y -v error -i sample.mp4 -vf "fps=3/2,scale=200:-1,tile=12x3" -frames:v 1 s2.jpg
