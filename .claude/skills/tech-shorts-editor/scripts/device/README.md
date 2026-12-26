# Live device: a realistic phone whose own screens run (style approved by the user on 26 December 2026)
Everything on screen follows only from the time t: `draw(t)` in time.js. 60 fps, a 36 s video renders in under 2 minutes.
1. New folder: copy `iphone.html` as page.html, `stills.cjs`, `shoot.cjs`; `ln -s ../../fonts fonts`; `mkdir ic; python3 -I icons.py` (real current app icons from the App Store by id; not kept in the project). `ic/settings.png` is not in the store: cut it from a real screenshot.
2. Write time.js (start from `examples/live-device/clean_home_time.js`): CAPS (texts, `*word*` = lime box, `#1` = step number), CAM (time, point on the stage, zoom), TAPS (time, x, y on the 402 x 874 screen, length), then the state of every screen.
3. `node stills.cjs st 1 2.5 ..` first (NODE_PATH=$(npm root -g)), look closely, then snd.py (taps, whooshes at the camera moves), `node shoot.cjs`, `bash join.sh SECONDS MOOD`.
Rules:
- Menus and names exactly as in the maker's current guide (support.apple.com, Samsung, Google, Microsoft) or a real screenshot; never invent a panel. Say to the user what was rebuilt without a screenshot.
- The finger touches the middle of the button; the screen reacts 0.05 s later; the button is visible at that moment. Only one "Done" at a time.
- Whole phone visible in normal scenes, zoom 2 to 2.35 only to the place being talked about. Other phone in the background at 28 %.
- Glass = `backdrop-filter` (without -webkit-). Close a screen with display:none, not visibility.
- With a voice-over: every tap at the moment the word is spoken (word times).
- No real names, mail addresses or photos of people on the screens. Dates in widget and calendar icon must agree.
