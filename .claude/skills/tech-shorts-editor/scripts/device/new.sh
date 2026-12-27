# new.sh FOLDER iphone|iphone_settings|watch|galaxy_watch|windows|samsung|mac|whatsapp|iphone_duo : prepares the folder of a new video (page, tools, fonts, app icons). Then write time.js and snd.py.
D=$(cd "$(dirname "$0")" && pwd); K=$2; P=$2; [ "$K" = whatsapp ] && P=iphone_settings; mkdir -p "$1/st"; cd "$1"; cp $D/$P.html page.html; cp $D/{stills,shoot}.cjs $D/fxlib.py $D/pace.js .; ln -sfn $D/../../fonts fonts
S="ic/settings.png is still needed (cut from a real screenshot)"; export NODE_PATH=$(npm root -g)
case $K in iphone_duo) python3 -I $D/icons.py ic; python3 -I $D/duo_photos.py .; cp $D/looks/lime.js $D/duo_test.* .; echo "$S";;
iphone*) python3 -I $D/icons.py ic; echo "$S";;
whatsapp) python3 -I $D/icons.py ic; cp $D/app_whatsapp.js app.js; sed -i 's#<script src=time.js>#<script src=app.js></script><script src=time.js>#' page.html; echo "$S";;
watch) cp $D/watch_icons.js .; echo "phone.png (only if an iPhone appears): node $D/iphone_lock.cjs PAGE_OF_AN_IPHONE_VIDEO (clean_home)";;
galaxy_watch) python3 -I $D/icons.py . gmaps spotify whatsapp youtube; echo "phone.png (only if the phone rings): node $D/samsung_ring.cjs PAGE_OF_A_SAMSUNG_VIDEO";;
windows) python3 -I $D/monitor.py .; python3 -I $D/icons.py . edge onedrive outlook word chrome whatsapp discord spotify gmail;; samsung) python3 -I $D/icons.py ic youtube whatsapp instagram gmaps gmail chrome;;
mac) python3 -I $D/icons.py ic safari messages mail maps photos facetime phone calendar notes reminders music; echo "$S";;
esac
