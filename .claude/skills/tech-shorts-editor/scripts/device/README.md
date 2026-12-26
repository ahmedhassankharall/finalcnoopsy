# Live device: a realistic phone whose own screens run (style approved by the user on 26 December 2026)
Everything on screen follows only from the time t: `draw(t)` in time.js. 60 fps, a 36 s video renders in under 2 minutes.
1. `bash new.sh FOLDER iphone|iphone_settings|watch|windows|samsung|mac` (copies the page and tools, loads the current app icons from the App Store; icons are never kept in the project). `ic/settings.png` is not in the store: cut it from a real screenshot.
2. Write time.js (start from `examples/live-device/clean_home_time.js`): CAPS (texts, `*word*` = lime box, `#1` = step number), CAM (time, point on the stage, zoom), TAPS (time, x, y on the 402 x 874 screen, length), then the state of every screen.
3. `node stills.cjs st 1 2.5 ..` first (NODE_PATH=$(npm root -g)), look closely, then snd.py (taps, whooshes at the camera moves), `node shoot.cjs`, `bash join.sh SECONDS MOOD`.
Rules:
- Menus and names exactly as in the maker's current guide (support.apple.com, Samsung, Google, Microsoft) or a real screenshot; never invent a panel. Say to the user what was rebuilt without a screenshot.
- The finger touches the middle of the button; the screen reacts 0.05 s later; the button is visible at that moment. Only one "Done" at a time.
- Whole phone visible in normal scenes, zoom 2 to 2.35 only to the place being talked about. Other phone in the background at 28 %.
- Glass = `backdrop-filter` (without -webkit-). Close a screen with display:none, not visibility.
- With a voice-over: every tap at the moment the word is spoken (word times).
- No real names, mail addresses or photos of people on the screens. Dates in widget and calendar icon must agree.
## Devices (all approved by the user: iPhone "Style approved", Watch and Windows "Save both", Samsung "Save Samsung", Mac "Save Mac", 26 December 2026)
- `iphone.html`: two iPhones, Home Screen with edit mode, Customize panel, pages view, widgets, Settings. Example clean_home.
- `iphone_settings.html`: one iPhone with the full Settings list and pages (Apps, app page, Location, Battery, Charging, Phone, Incoming Calls, Display), call banner, full-screen call, dark mode by colour variables, cards that show the effect. New pages with `mkp(title, html)`, order in NAV. Example iphone_4_settings.
- `watch.html`: Apple Watch (416 x 496 screen) with face, Control Center, Water Lock, Battery, Low Power; crown, side button. Example watch_control_center.
- `windows.html`: monitor (1200 x 685), taskbar, Start menu, narrow Settings window with side menu, pages, drop-downs, switches, toasts, browser, mouse pointer that goes from click to click (CL). New pages with `page(id, "A>B", html)`. Example windows_5_settings.
- `samsung.html`: Galaxy S26 with One UI 9 (screen 392 x 849): Home, full Settings list, Advanced features, Side button, Long press, Battery, Battery protection with slider, Display, Navigation bar, Quick Panel with edit mode (sizes, minus), Gemini box, power menu, buttons or swipe handle. New pages with `mk(title, html)`, order in NAV. Example samsung_4_settings. Not a stand-in for other Android brands.
- `mac.html`: MacBook with macOS 27 (screen 1200 x 750): menu bar, Apple menu, Dock (can hide), System Settings with the full sidebar (SR) and the pages Appearance, Trackpad, Desktop & Dock, Menu Bar, sheets for Hot Corners and Battery Options, lock screen, trackpad picture, pointer with ways (WAY) and clicks (CL). New pages with `mk(title, html)`. Example mac_4_settings.
- Still to build: Android watch.
- A new page slides in fully opaque; two half-transparent pages at once look like a mistake.
- `node shoot.cjs` renders all 4 parts, `node shoot.cjs 2` only part 2 (0-3) after a small correction; then join.sh again.
- Names change: check every path of an article against the maker's current guide (2026: Windows "General" is "Recommendations & offers"; iPhone app settings are under Settings > Apps). The text must say exactly what happens ("4 switch", not "sab").
- Gradients used by several drawings must be defined in one that is always visible.
