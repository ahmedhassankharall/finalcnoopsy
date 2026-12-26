# look.sh FOLDER premium|cinematic : puts an editing look over a video folder made with new.sh (after time.js exists). Then change the texts, camera (KA/KB) and times in look.js.
H=$(cd "$(dirname "$0")" && pwd); cd "$1"; cat $H/base.js $H/$2.js > look.js
echo "window.draw=R=>{RAW(inner(R));document.getElementById('end').style.display='none';VW.style.opacity=1;VW.style.transform='';LOOK(R)};window.END=LEN;" >> look.js
grep -q look.js page.html || sed -i 's#<script src=pace.js></script>#<script src=look.js></script><script src=pace.js></script>#' page.html
