# voiced.sh FOLDER faceless|talking_head VOICE.wav : new folder with one of the two approved looks (Back Tap video as the start). Then change texts, times, pages. settings.png must be in FOLDER/ic (see new.sh).
H=$(cd "$(dirname "$0")" && pwd); X=$H/../../../examples/live-device; bash $H/../new.sh "$1" iphone_settings; cp "$3" "$1/voice.wav"; cd "$1"; python3 $H/photos.py .; python3 $H/voice_env.py voice.wav > env.js
cp $X/back_tap_$2_time.js bt.js; cp $X/back_tap_$2_look.js look2.js; cp $X/back_tap_$2_snd.py snd.py; sed 's/^const RAW=window.draw,LEN=.*$/const RAW=window.draw,LEN=23.8;/' $H/base.js | cat - look2.js > look.js
sed -i 's#<script src=time.js></script><script src=pace.js></script>#<script src=env.js></script><script src=bt.js></script><script src=look.js></script>#' page.html
[ $2 = talking_head ] && node $H/front.cjs; ls
