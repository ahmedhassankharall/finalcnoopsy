# Real 3D scenes (three.js, rendered without a GPU, about 0.3 s per picture)
Style approved by the user on 26 December 2026 ("iPhone Making" videos). No people, no logos.
- In an own folder: `npm i three@0.170 world-atlas topojson-client esbuild`, copy the files, `npx esbuild shots.js --bundle --loader:.json=json --loader:.png=dataurl --outfile=shots.b.js`
- `node look.cjs x NAME:t:length ..` = stills of scenes (always look at them first); `shoot.cjs` = all frames of a bundle.
- `lib3d.js`: stage (light, background), phone() with `userData.explode(0..1)` (screen, chip, board, battery, cameras, frame, back), box, slab, lens, plane.
- `shots.js`: scenes: hero, explode, design, dummy, model, drop, water, fix, parts200, lines94, screw, camin, battery, test, pack, unbox, boxes, factory, factoryoff, city, globe (g_*: china, tariff, shift, vietnam, all, taiwan, korea, japan, usa), single parts (p_*), sensor, together, four, same.
- The globe has no country borders on purpose (only land and pins).
- `shootall.cjs LIST.json OUTDIR WORKERS`: LIST = [{f: file, n: scene, d: seconds}]; writes one mp4 per shot (d + 0.9 s), skips finished ones.
