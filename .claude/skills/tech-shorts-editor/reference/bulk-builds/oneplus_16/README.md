OnePlus 16 short (rendered: `deliverables/oneplus_16_1080p.mp4`, 78.3 s, -14 LUFS).
- A-roll: Google Drive file 1OIYrW7vaWAwa9kjpXFmEKNSsRQsWSZNk -> raw.mp4 (1920x1080, 25 fps, 81.7 s). `segs.json` = kept ranges (75.5 s voice).
- To continue in a new container: copy `a/` and `segs.json` to a work folder with raw.mp4, run `build.py head`, `scripts/matte.py` (head cut-out), `shots`, then `render`
  (adds whoosh at -20 dB, ducked music, -14 LUFS). `lens.json` = measured length of each kept range.
- Pictures: OnePlus launch page www.oneplus.com/cn/16 (people pictures not used). Lens order from OnePlus's own exploded view:
  main = top-left, 3x periscope telephoto = below it, ultrawide = top-right, flash = bottom-right.
- Open point: the voice says "chaar saal ke updates"; OnePlus's page says 4 major OS upgrades within 5 years. Card says "4 OS Updates".
