# new.sh FOLDER iphone|iphone_settings|watch|windows|samsung|mac : prepares the folder of a new video (page, tools, fonts, app icons). Then write time.js and snd.py.
D=$(cd "$(dirname "$0")" && pwd); mkdir -p "$1/st"; cd "$1"; cp $D/$2.html page.html; cp $D/{stills,shoot}.cjs $D/fxlib.py .; ln -sfn $D/../../fonts fonts
case $2 in iphone*) python3 -I $D/icons.py ic; echo "ic/settings.png is still needed (cut from a real screenshot)";; watch) cp $D/watch_icons.js .; echo "phone.png (only if an iPhone appears): node $D/phone_picture.cjs PAGE_OF_AN_IPHONE_VIDEO";; windows) python3 -I $D/icons.py . edge onedrive outlook word chrome whatsapp discord spotify gmail;; samsung) python3 -I $D/icons.py ic youtube whatsapp instagram gmaps gmail chrome;;
mac) python3 -I $D/icons.py ic safari messages mail maps photos facetime phone calendar notes reminders music; echo "ic/settings.png is still needed (cut from a real screenshot)";;
esac
