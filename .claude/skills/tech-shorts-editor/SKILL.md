---
name: tech-shorts-editor
description: Edit a raw talking-head tech video into a finished short (9:16) or long (16:9) video in the Gyan Therapy style (default) or DasIstJay style - dead-air removal, word-level transcription, zooms, B-roll, and animated motion-graphic cards (glass spec pills, spec cards, spec sheets with price, price text, hook word pills, numbered badges, big titles, subscribe card), SFX and ducked music. Use when the user asks to edit, cut, caption, add cards/graphics to, or "make a short/reel" from a video file. Also writes the voice-over script (Roman Urdu, under 60 s, written so ElevenLabs reads it correctly) from a review link or a video transcript: see script-writing.md.
---

# Tech Shorts Editor

`scripts/edit.py` does the mechanical work (Python + ffmpeg + Pillow). **You** make the editorial
decisions by rewriting `work/<video name>/plan.json` between the `plan` and `render` stages.
The numbers below were measured from 11 reference shorts (7 Gyan Therapy, 4 DasIstJay); raw
measurements are in `reference/forensics.md`.

## 0. Workflow

The user is a beginner on Windows. Run Python as `py` (macOS/Linux: `python3`). Always quote paths.

```bash
py -m pip install faster-whisper numpy pillow      # once; ffmpeg must be installed too
py .claude/skills/tech-shorts-editor/scripts/edit.py cut        "C:\path\video.mp4" --preset gyan
py .claude/skills/tech-shorts-editor/scripts/edit.py transcribe "C:\path\video.mp4" --lang ur
py .claude/skills/tech-shorts-editor/scripts/edit.py plan       "C:\path\video.mp4" --preset gyan
#  -> read work/<name>/words.json, rewrite work/<name>/plan.json using sections 1-6
py .claude/skills/tech-shorts-editor/scripts/edit.py render     "C:\path\video.mp4"
py .claude/skills/tech-shorts-editor/scripts/edit.py demo       # preview of every card type
```

1. Preset: `gyan` unless the user asks for `jay`. Orientation follows the input
   (`--format vertical|horizontal` to force). Long horizontal videos use the same rules.
2. Run `cut`, `transcribe`, `plan`. The auto plan is a rough baseline, not the edit.
3. Read `words.json`, then rewrite `plan.json`: cards, zooms, B-roll, SFX (sections 2-6).
   All on-screen text must be in **Latin letters** (Roman Urdu/Hindi or English). Whisper often
   returns Urdu or Devanagari script; transliterate it yourself. The auto plan drops such cards.
4. `render`, then extract 6-8 frames with ffmpeg and look at them. Fix and render again.
5. Report: output path, seconds of dead air removed (in `work/<name>/meta.json`), cards added,
   and anything you could not do. If a command fails, fix the cause and continue.

Files the user can put next to the video: `broll/` (clips, screenshots, product PNGs with
transparent background), `bgm.mp3`, `avatar.png` (channel picture for the subscribe card).
Set the channel name once in `presets/gyan.json` under `channel`. Custom sounds: `whoosh.wav`,
`pop.wav`, `click.wav`, `ding.wav`, `riser.wav` in the skill's `sfx/` folder replace the
synthesised placeholders.

If the user only asks for one thing ("add a spec card at 12 s", "put a price here"), edit
`plan.json` for that and re-run `render`; do not redo the whole edit.

## 1. Pacing and cuts

| Rule | Gyan | Jay |
|---|---|---|
| Final length (short) | 55-91 s | 73-84 s |
| Average shot length | 1.9-2.9 s | 1.6-1.9 s |
| Longest shot | 10 s (one continuous screen demo) | 6 s |
| Flash-cut bursts (3-4 cuts in 0.1 s) | 0-1 per video | 2-4, on topic changes |
| Speech rate | 2.3-3.6 words/s | 2.6-3.0 words/s |
| Pauses over 0.12 s left in | 0-3 | 1-2 |

- Remove every pause of 250 ms or more below -35 dB, keep 60 ms padding each side (preset `cut`).
  Delete false starts and repeated takes by hand: keep the last take.
- Speech starts within 0.2 s of the first frame. Tail after the last word: 0.4-0.7 s.
- Something must change on screen (cut, zoom, card in or out) at least every 3 s (gyan) / 2 s (jay).
- Talking head is on screen about 30% of the time: it returns every 8-12 s for 1-4 s.

## 2. The first 3 seconds

**Gyan (default)**
- 0.0-1.0 s: creator already holding the product near the lens, mid-gesture.
- A `price` card in the lower third when the hook is about money (`Rs 15K` then `Rs 60K`), or a brand
  or product name as a `display` card at the top.
- Optional `words` cards: the spoken hook, two words per screen, at 60% height, first 3 s only.
- 1-5 s: three or four shots of 0.8-1.8 s, each with a fast push-in (1.22-1.45x within the shot).
- 5-6 s: `whoosh` and cut into the first B-roll or a full-screen source screenshot.

**Jay**
- 0.0-0.4 s: zoom-blur settle 1.25x -> 1.0x plus a whoosh.
- 0.15-3.5 s: `display` card at centre: one big keyword (size 190) and a `sub` line of at most 20 characters.
- First B-roll cut between 2.0 and 3.9 s; optional 1 s meme clip at 5-6 s.

## 3. Zoom matrix

Talking head framing: chest-up, top of head at 8-12% of frame height, eyes at 25-30%.

| Trigger | Action | `zooms` entry |
|---|---|---|
| Emphasis word, number, price, product name | punch to 1.12x from 50 ms before the word to sentence end | `{"start":s,"end":e,"from":1.12,"to":1.12}` |
| Neutral sentence over 2 s | creep 1.0 -> 1.08x | `{"from":1.0,"to":1.08,"ease":"linear"}` |
| New sentence, return from B-roll | back to 1.0x: leave a gap between entries | none |
| Question to viewer, punchline | 1.20x for at most 1 s | `{"from":1.2,"to":1.2}` |
| Gyan hook shots | 1.0 -> 1.3x across a 0.8-1.8 s shot | `{"from":1.0,"to":1.3,"ease":"out"}` |
| B-roll clip | slow push 1.04x (gyan) / 1.06x (jay), automatic | `zoom_to` on the b-roll entry |

Entries must not overlap. Alternate punch, static, creep; never two punches in a row.

## 4. Card catalogue

Every card: `{"type": ..., "start": seconds, "end": seconds}` plus the fields below. Optional on
any card: `"x"` and `"y"` (centre, 0-1 fraction of the frame), `"scale"` (1.0 = default size).
In text, `*asterisks*` mark the bold part: `"*6500 mAh* Battery"`. Write prices with `Rs` (the user is in Pakistan), e.g. `Rs 36,999`; a `₹` in a sheet price is turned into `Rs`.

| Type | Looks like | Fields | Default y | Use for |
|---|---|---|---|---|
| `pill` | blue glass pill, bold value + light descriptor, wipes in | `text` (string, or list for stacked pills that appear one by one); optional `top`, `bottom` colours | 0.16 | one spec per B-roll shot: `"*45W* Charging"` |
| `pill` + `fill` | solid colour pill, dark text, pops in | `text`, `fill` (hex) | set `y` | calls to action: `SAVE THIS?` `#FFF3A6`, `& SHARE` `#C9F2D4` |
| `spec` | mint glass card, 2-4 centred lines; with `"style": "white"` a white card, italic, left-aligned | `lines` (list, with `*bold*` parts) | 0.20 | chipset + RAM + storage together |
| `tag` | small white name tag, top-left; `"progress": true` adds a yellow bar along the top that fills over the tag's duration | `text` | 0.066 | which product is on screen, for a whole product segment |
| `product` | thin brand line, then the model in italic serif on a colour bar | `model`, optional `brand`, `bar` (hex), `color`, `model_color` | 0.21 | first shot of each product |
| `sheet` | full-screen spec sheet matched to the Gyan Therapy reference: paper-textured tinted top with the product picture and its shadow, name chip, white panel whose wavy edges slide sideways (top edge right, bottom edge left), Google Sans rows with an icon each, and a price pill on a dark band. Arrives with a 2-frame vertical blur, "Offer Price -" is already there and the price digits grow in one by one in a top-to-bottom colour gradient, two tags swing on strings, hard cut out | `title`, `rows` (up to 8; icons are picked from the words, long rows wrap at ` \| ` or ` + `, or use `\n`), `price` (`"Offer Price - Rs 36,999"`; long prices shrink to fit), `image` (product picture; a plain white background is removed automatically), `tint` (pale hex), optional `dark` (band colour), `badges` (up to 2: text like `"SALE"` or a PNG path), `icons` (display, chip, storage, battery, camera, water, os) | full screen | product summary, 2-3 s each; one per product in a deal list. Pick `tint` as a pale version of the phone colour and `dark` as a deep version of it. Approved by the user as the reference look: do not restyle it |
| `price` | huge italic gradient numbers with white outline | `lines` (1-2 strings, or `{"text","color"}` with color green, cyan, yellow, red, white, purple) | 0.68 | price ranges in the hook, discounts |
| `words` | one glass pill per word, each pops on its own time | `words`: `[{"text":"KYA","t":0.0},{"text":"AAPNE","t":0.35}]` (`t` = seconds after card start) | 0.60 | hook only, max 2-3 words per card |
| `display` | big display lettering with soft shadow, pops in | `text` (string or list of lines), optional `sub`, `color` (hex or gradient name), `size` (150 default) | 0.48 | product/chip names at top (`y` 0.13), Jay one-word captions, hook titles |
| `text` | plain line of text, wipes in | `text`, optional `sub`, `color`, `size`, `align` | 0.14 | quiet captions over clean B-roll (dark colour on light backgrounds) |
| `badge` | numbered blue circle | `text` (`"1"`) | 0.07 | "first... second..." lists, on the talking head |
| `subscribe` | glass card: avatar, channel name, tagline, button that turns to "Subscribed" | optional `name`, `tagline`, `avatar`, `button`; defaults from the preset | 0.72 | last 3-4 s |

Rules for cards:
- One idea per shot. A card stays 3-3.5 s or for the whole shot (specs up to 6 s, sheets 2-3 s).
- Top cards sit at y 0.12-0.20 so they never cover the product. On the talking head keep
  cards below the chin (y 0.48 or lower) or above the head (y 0.07).
- Text is values and names, never sentences: 26 characters per line at most.
- Gyan style has no running subtitles. Jay style: single `display` words, UPPERCASE, only on
  the talking head, 0.4-1.1 s each, at most three in a row, never over B-roll.
- Captions are white. Do not add yellow/green karaoke highlighting unless the user asks.
- Horizontal (16:9) video: keep top cards at y 0.12-0.18 and use `x` 0.25 or 0.75 to place a
  card beside the speaker instead of over them.

## 5. What to add where

Scan the transcript and add cards and B-roll (files from the user's `broll/` folder).

| Transcript contains | Add |
|---|---|
| Product name, first mention | full-screen product shot 2-4 s + `display` card at y 0.13 |
| Spec with a unit (mAh, MP, Hz, W, GB, nits, nm, inch) | `pill`: `"*VALUE UNIT* Descriptor"`, plus `click` |
| Three related specs in one breath | `spec` card with three lines |
| Price, offer, discount | `price` card (hook) or `pill` (`"*Price* - Rs 64,999"`), plus `ding` |
| Full product recap or a list of deals | `sheet` per product, 2-3 s each |
| "vs", "compared to" | two B-roll clips, `left_half` + `right_half`, name `pill` on each side (`x` 0.25 / 0.75) |
| App, website, article, setting | screenshot or screen recording, full screen, 2-5 s |
| Camera quality | 4-6 sample photos, 1 s each |
| "first", "second", "number three" | `badge` on the talking head |
| Joke or exaggeration | 1-1.5 s meme clip, full screen |
| End of video | `subscribe` card for the last 3.5 s (jay: two colour pills) |

**Multi-phone deal or "best under a price" videos**: follow the per-product loop in
`reference/budget-smartphones/notes.md` - `price` range in the hook; then for each phone a
`tag` (with `progress`) for the whole segment, a `product` title on the hero shot (2.3 s), a
white `spec` card over B-roll (3.5 s), and a `sheet` with the offer price (2.1 s). Pick the
sheet `tint` and the title `bar` from the phone's colour. About 13 s per phone.

B-roll entry: `{"start": 12.4, "end": 15.0, "file": "broll/camera.mp4", "layout": "full"}`;
layouts: `full`, `top_half`, `bottom_half`, `left_half`, `right_half`. If there is no B-roll,
say so and rely on zooms and cards. Never invent footage, specs or prices: every value on a
card must come from the transcript or from the user.

## 6. Audio and SFX

Reference loudness: -12.5 to -14.7 LUFS, loudness range 1.4-3.9 LU. A sharp sound lands on
20-30% of Gyan's cuts and 40-50% of Jay's. The audio was measured, not listened to, so the
sound *types* below are the conventional choice for each event.

| Element | Level | When |
|---|---|---|
| Voice | -14 LUFS, true peak -1.0 dB, high-pass 80 Hz, 3:1 compression | automatic |
| Music | -22 dB (gyan) / -20 dB (jay) under the voice, ducked 6:1, 1 s fade-out | `bgm.mp3`, whole video |
| `whoosh` | -14 dB | frame 0; cuts into B-roll during the hook; sheet appearing |
| `pop` | -16 dB | `words`, `badge`, `price`, colour pills |
| `click` | -16 dB | `pill`, `spec`, `text` wiping in |
| `ding` | -12 dB | prices, subscribe card |
| `riser` | -14 dB, 1 s | before the verdict, ending on the cut |

SFX entry: `{"t": 4.06, "name": "pop"}` (optional `"db"`). The script already plays each sound
30 ms early. One sound per 3-4 s (gyan) or 1.5-2.5 s (jay); never two inside 0.25 s.

## 7. Checks before handing over

- `ffprobe`: duration, size (1080x1920 or 1920x1080), 30 fps, audio present.
- Loudness within 1 LU of -14: `ffmpeg -i out.mp4 -af ebur128 -f null -`.
- Frames at 0.3 s, 2 s, each card type used, one B-roll, the last 2 s: text inside the frame,
  nothing over the face, no two cards overlapping, no empty boxes (missing glyphs).

### Never again: every mistake the user (or a check) has found so far
Go through this list for EVERY video before it is sent ("must save in our rules so we don't make these mistakes every time", user, 24 December 2026).

| # | Mistake | Check / tool |
|---|---|---|
| 1 | Phone screens, apps, icons or chips drawn by us instead of real ones | every picture has a source in SOURCES.md; "Real screenshots only" below |
| 2 | E-mail, name, phone or account number, Wi-Fi name, address, licence plate, serial number readable in a screenshot | look at every screenshot enlarged; `scripts/blur_details.py`, also when it is only half a second on screen |
| 3 | A person other than the user (photo, profile picture, reflection, transition frame) | contact sheet with one frame per second, all pictures in `a/` |
| 4 | Bits of the chair or the wall at ears, hair, neck; ear or hair cut away; light spots above the ear | `matte_check.py` (40 moments), `ear_check.py` (whole video), `ear_pairs.py` (original next to cut-out) |
| 5 | Outline of the head flickers, a piece of ear, jaw or hair is missing for one to three frames | after every `matte`: `deglitch.py` (repairs it), then `jump_check.py`: every jump over about 8 px is looked at |
| 6 | Fingers with dark lines, cut tips, stretched stripes | `hand_moments.py`, then those frames in full size |
| 7 | Shalwar or anything below the shirt visible, mirrored writing on the shirt | frames with the speaker, `"flip"` |
| 8 | Face too dark, too yellow or washed out | one graded frame next to the approved one (tone 1) |
| 9 | Wrong number on screen, voice and screen say different things, comparison bars not in true proportion | `numbers_check.py`, all numbers in words, maker's page |
| 10 | Repeated words, half sentences, long pauses | `final_text.py`: read the transcript of the FINISHED file |
| 11 | Scene starts with an empty page or an empty upper half; text too short on screen | `timing_check.py`, `layout_check.py`; on the finished file `empty_check.py DIR` (in a "full" scene the picture starts WITH the scene) |
| 12 | Callout on the wrong lens, black outline on callout lines, caption not between the two windows | frames of every camera scene and every split scene |
| 13 | Price note in the middle of the video | only on the closing sheet |
| 14 | Another channel's logo, watermark or burned-in text in a clip or PICTURE (GSMArena on a charger, a news site on a Weibo post) | contact sheet of the clip; every picture in `a/` enlarged, all four corners |
| 15 | Sound too loud or disturbing | -14 LUFS, true peak under -1.5 dB, approved sound recipe |
| 16 | Videos sent one by one, or before all checks are done | whole batch in one message |
| 17 | A label or text is partly behind his hair ("Update aaj hi kar lein" lost "aaj hi") or behind his round window | `covered_check.py` after `matte`; in the big-frame layout nothing below about y 770 |
| 18 | A number that counts up shows something false for a moment ("IP45" on its way to IP64) | count up only amounts (mAh, W, MP, FPS, g); ratings, model names, prices and versions appear at once |
| 19 | The face turns brighter and yellower in the middle of the video and back again (stored model results were used without the skin mask of the same frame) | `tone_check.py DIR` after every `matte`: "colour steady"; every other line is looked at (a hand in front of the face is fine) |
| 20 | A small black triangle of the chair stays between beard and a LIGHT collar (One UI 1.5 s, Motorola 47.5 s) | since 25 December 2026 `edges.py` does it by itself (`chair_corner`); older cut-outs: `corner_fix.py DIR`; look at both sides of the neck at full size, not only at the ears |
| 21 | At a cut his picture jumps one frame before the scene changes (a tiny flicker) | the engine starts such scenes exactly on the cut since 25 December 2026; `cutsync.py DIR` on the finished file must say "always change together" |
| 22 | A unit written twice (`6.8" INCH`) or a sign that says the same as the word beside it | read every text on screen once aloud; `6.8" screen` or `6.8 INCH`, never both |
| 23 | A word is said twice at a cut ("Ye leak | Ye leak Debayan Roy", Reno 18 Pro); the transcript showed it only once | right after `cut`: `voice_joint_check.py DIR` compares the SOUND before and after every cut (0.8 and more = said twice), `voice_repeat_check.py` the whole voice |
| 24 | The last word of a sentence loses its end ("bari batte-", "backup mein" without "thi", "mil jate" without "hain"); a rest of the next take stays ("N-") | right after `cut`, BEFORE the cut-out: `voice_tail_check.py DIR` (every end must fade out), `voice_flow_check.py DIR`, `voice_silence.py`. Transcripts guess missing words, so they prove nothing here. Send the user the cut voices before the renders (he asked for it on 25 December 2026) |
| 25 | Black shirt: a piece of the black chair beside the ear shows for 5-8 frames and flickers (Nothing Phone (4c), 0-5 s): there the chair looks like clothes | solved in `edges.py`: clothes are never beside the ear. After the cut-out `deglitch.py`, then `deglitch.py long` (thick patches that show for up to 10 frames, only from the ear down: without these limits it cut away real hair of a quickly moving head in the Honor video; look at `cut_before` against the result when it reports more than 1000 px), then `jump_check.py`: every place with more than about 15 px is LOOKED at (`orig` picture above, cut-out below) before the render |
| 26 | A repair in `voice.wav` (muted rest of a word, soft ending) was not in the finished video, because the sound came from `head.mp4` | solved: `render` takes the sound from `voice.wav`. Never repair the sound of `head.mp4` |
| 27 | Black shirt: a beige smear of about 25 px in the corner between neck and shoulder; a white dot of 6 px (wall) between the top of the ear and the hair | solved in `edges.py` step 5 (the strip of cloth keeps the colour of the cloth; a bit of white wall is never kept). Look at the corner with `zoomcorner.py` when the shirt is dark |
| 28 | After a new cut a scene started 2 frames behind the cut (Motorola, Google Messages, Nova 17) or 7 frames before it (Nothing, Turbo 6): it looks like a stutter | `scene_on_cut.py DIR` after every change of `segs.json` or `scenes.py`; scenes start exactly on the cut |
| 29 | Holes in the shirt between the fingers (up to 3500 px, 0.1 to 1 s: One UI 189 frames, iOS 67, Nothing 201), at the inside of the collar, a strip at the picture's edge for one frame (Honor 2.57 s): the wall shines through. All head checks were green, the holes are below the head | `holes.py` after `deglitch.py` (the production line does it); LOOK at every place it names (`holeview.py`: recording, before, after). Places marked "left" must be a real gap between arm and body |
| 30 | A repair step itself did damage twice (cut real hair, cut notches into a moving finger) | after every automatic repair compare `cut_before` with the result at the biggest places, before the render |
| 31 | A breath before the first word (iPhone Myths 2, found by the user), breaths and small gaps between sentences, a bump of the microphone at the very start (Myths 7), a key click at the end (Myths 9) stayed in; pause detection by level alone does not see them, because a breath is as loud as a soft consonant | `breath.py IN.wav OUT.wav warp.json` for EVERY voice, talking head or voice-over: level + voice detector, leaves 0.09 s between words. Afterwards compare the transcripts before and after (no word may be missing) and list what is still quieter than -13 dB for 0.2 s or longer (nothing over about 0.25 s) |
| 31c | The breath remover cut softly spoken last words ("hai", "abhi tak", "hain") and the soft end of "chahiye": level alone cannot tell them from a breath | since 25 December 2026 `breath.py` also measures the pitch (a soft word 0.7 to 1.0, a breath 0.2 to 0.5). After every cut ALWAYS compare the transcripts and listen to every word that is fewer than before, old against new, BEFORE sending |
| 31b | Breaths found in an already FINISHED talking-head video | `talkcut.py DIR FINISHED.mp4 OUT.mp4`: takes whole frames out of picture and voice (no new cut-out or render), prefers scene changes, never cuts into the opening movement of a scene, builds the sound again. First prove that voice.wav belongs to the finished file (same shift everywhere), afterwards check sync, left-over gaps and the frames before / after each cut |
| 32 | A bar or number compared with the wrong thing ("3x" was weak Wi-Fi against Wi-Fi OFF, not against a normal signal); a quote with the wrong source (How-To Geek's sentence about MakeUseOf's test) | read the whole sentence of the article, not only the number; the source under a quote is the page that wrote the sentence |

A flaw found in one video is looked for in all others of the batch, and the check for it goes into this table.

## 8. Landscape footage in a vertical video

The user films landscape (talking head and B-roll) and publishes vertical. `cut` keeps the whole
frame; `render` decides the framing from these `plan.json` fields.

- **Hand-made cut list**: `work/<name>/keep.json` = `{"segments": [[start, end], ...], "tail_pad": 2.8}`.
  Segments may be re-ordered (intro first, then points). `tail_pad` adds silent seconds for a closing sheet.
- **`head`**: `{"x": 0.5, "y": 0.28}` = where the speaker's face is in the raw frame.
- **`layout`**: list of `{"start", "end", "mode"}` covering the whole video. Modes:
  - `full`: speaker fills the screen (hook, a punchy line). Keep it short: the crop is soft.
  - `bottom` / `top`: speaker in one half, B-roll with `"layout": "top_half"` / `"bottom_half"` in the other.
    The user's favourite; use it for comparisons and wide shots such as landscape gaming.
  - `circle`: B-roll fills the screen, speaker in a circle bottom-left (`head.circle`: `size`, `x`, `y`, `zoom`).
  - `hidden`: no speaker (full-screen sheet).
  - `split` (Techiebist style, see `reference/smartphone-review/notes.md`): cream squared-paper background, two rounded
    windows (972 x 864, 54 px side margins, 102 px gap): B-roll with `"layout": "split_top"` on top, speaker below
    (`head.split_zoom` 1.12, `head.split_y` 0). Use it for about 35-40% of a review, with a speaker-only beat of 1-2 s
    between B-roll blocks. Text that belongs to the B-roll goes inside the top window (`glow` card at y about 0.41).
- **`transitions`**: `[{"t": 6.0, "type": "blur"}, {"t": 1.7, "type": "flash"}]`. `flash` (warm, 0.35 s) goes between
  the speaker and a B-roll block; `blur` (0.6 s) goes between a full-screen B-roll and a split.
- **Circle defaults** (measured from the reference): 394 px, white 13 px ring, bottom-right at x 0.748, y 0.854
  of the frame; `head.circle` can override `size`, `x`, `y`.
- **`glow` card** (yellow-glow text, `*yellow*` markup, other words white): `{"type": "glow", "lines": ["*Dimensity 6300*", "8GB RAM"], "y": 0.41}`.
- **B-roll entry extras**: `ss` (start inside a long source file), `center` (where the product is in
  the source, 0 left .. 1 right; it is moved to the middle), `headroom` (0-0.15: push the clip down to
  leave room for a card above the product), `h_frac` (below 1 shows more of a wide clip), `y`.

Rules the user gave after the first edit (follow them every time):

1. **One clean clip per area.** Never put a blurred or duplicate copy of the clip above, below or
   behind it. Fill the box with the clip itself.
2. **Product in the middle.** Measure where the product is in each B-roll shot and set `center` so
   it sits in the middle of its box, even if it is off to one side in the source.
3. **Cards never sit on the product.** Use `headroom` so the card is above the phone, and check a frame.
4. **Text on the talking head stays clear of the face.** In `full` mode put word pills at y 0.77,
   well below the chin.
5. **Use the space.** A wide shot (phone held sideways) fills its half; no empty strips around it.
6. Spec values on cards come from the user's spec sheet or their own words. If a spoken price is
   unclear, leave it out and ask.
7. **B-roll is product clips only.** When B-roll comes out of a long review video, drop every shot that
   shows the other video's host talking, any other person (camera-sample photos with people, the host
   holding the phone), and any other channel's logo or intro. Keep clips of the phone itself. Clips with
   burned-in text or graphics are used only when that text does not clash with the user's own cards.
   Cut the host out by comparing frames with a known host frame, merge neighbouring B-roll shots into
   numbered clips, show the user a numbered thumbnail sheet with times, and use only the clips the user
   keeps; they name the numbers to drop. The clip numbers belong to that one video and session.

Mistakes found in the final Moto G47 edit (the user's screenshots; check every frame for them before sending):

8. **Product cut off or off-centre.** A frame where the phone or the box is clipped at the left or right edge
   (opening shot of the box and phone, the "3.5mm jack" shot, the sideways phone in hand) is a fault. The product must be
   fully inside the frame, centred; if the source shot is too tight, pick another part of the clip or another clip.
9. **Shot without the product.** A B-roll shot where only a hand (with a ring) fills the frame and the phone is a sliver
   at the bottom is a fault. Every shot must show the phone itself, large, in the middle.
10. **The "II" in the user's screenshots is their video player's pause button**, not part of the video (it is not in the
    rendered frames). Do not try to remove it. Check the file itself, not the screenshots, for burned-in graphics.
11. **Another person in the b-roll or in a transition.** A blurred frame of the other video's host (man in glasses,
    black shirt) appeared full screen next to the circle. The ranges must be checked frame by frame, including the
    first and last 0.3 s of every clip and the blur-transition frames, because a clip that crosses a cut shows the host. Cause in the Moto edit: a clip range ran past the end of a product run
    (run end 297.05, clip end 297.3). Keep every clip range inside its run, with 0.1 s margin at both ends.
13. **Wide shots (two phones side by side, phone plus box) do not fit a 1080 px crop.** Use `h_frac` below 1 to show more of
14. **Every place in `post_<d>.txt` with more than 1,000 px "too much" is looked at enlarged in the FINISHED video** (`vidzoom.py`, 2x, all frames around it, not only a small strip): chair mesh beside the neck, white triangle between finger and neck, ragged finger edge, brown smudge. Repair: `recgrid.py` (recorded frame with coordinates), polygons in `reference/production-line/handcut/<d>.json`, `handcut.py DIR try OUT.jpg` to look, then `handcut.sh <d>`.
    - **Chair strip beside the neck over many frames** (white or light shirt, usually the right side): `meshcut.py DIR right X0 Y0 X1 Y1 count` tells whether it is there (dark shirts and hair give false numbers: look at the video), `try OUT.jpg frames..` shows the cut in lime. Check that the beard edge is one smooth line without bites and the collar stays whole. Then `meshcut.py DIR right X0 Y0 X1 Y1` and `KEEP=1 handcut.sh <d>`.
    - **White wall between arm and body on a DARK shirt** (holes.py fills small gaps with the recording, that is the white wall): look at the lower left corner of the video at the times in `hole_<d>.txt`; `wallcut.py DIR x=150:290 try OUT.jpg`, then `KEEP=1 handcut.sh <d>`.
    - **Last check of EVERY finished video: `stickout.py VIDEO OUT.jpg`** (40 s): finds dark or grey pieces that stick out beside the head for a few frames (V80 FE had a black piece of the chair at the ear for 0.3 s that no other check saw). Look at OUT.jpg; the round speaker picture and hair are normal.
    the width, or centre on the one phone the sentence is about (the port side for the headphone jack). A phone must never touch
    or cross the frame edge; if the phone is small in the shot, choose another shot rather than cropping the product.
12. **Check transition frames too**, not only mid-scene frames: sample at each transition time, minus 0.2 s and plus 0.2 s.

## 9. Voice-over script

When the user asks for a script (from a blog link or a transcript), read `script-writing.md` first and follow it.
The short version: Roman Urdu, to-the-point, **about 1,100 characters (spaces included), which is a voice just under 60 s**
(1,122 characters measured 59.4 s; about 195 spoken words); every number, unit and abbreviation written out as words (decimals are always
"point"), except the price, which is written in digits; no Hindi words; complete natural sentences, never fragments (cut facts, not grammar); one honest verdict;
unconfirmed facts listed outside the voice text.
Check each draft with `scripts/script_check.py`. For a script from a video, transcribe it first with
`scripts/transcript.py`; the approved model script is in `reference/script-examples/`. After the user generates the voice, transcribe it, compare, and
record any new mispronunciation in the table in `script-writing.md`.

## 10. Full-edit procedure used for the Moto G47 final (approved by the user)

Worked example: `reference/final-edit-example/moto-g47-build.py` (builds `keep.json` + `plan.json` from a scene table)
and `colour-grades.txt`. Steps, in this order, each with the user's approval before the heavy work:

1. **Storyboard first** (numbered thumbnails: layout, B-roll, text, timing per scene). Wait for "approved".
2. **Voice fixes by sentence, not by re-recording everything.** If one sentence is misread (a price), the user
   regenerates that sentence; splice it into the take at pause boundaries, match loudness, then verify by transcribing
   the result. Keep the fixed file as the new talking-head audio.
3. **Colour grade the speaker** (show 2-3 grades on one frame, the user picks). Grade A ("A" in `colour-grades.txt`) was
   approved for this speaker. Pass it as `"vf"` in `keep.json`; `cut` converts the head to 30 fps first (a 25 fps file would
   otherwise play 20 % fast).
4. **Circle method.** Never guess the face position. Measure the head top and chin in the source, then set
   `head.circle` = `{"side_px", "cx_px", "cy_px", "size", "x", "y"}` (exact source-pixel crop). Approved for this speaker: side 760,
   centre (1105, 456), diameter 0.463 of the width, placed at x 0.74, y 0.85. Show a mock circle before rendering; the user judges
   the head position; once they say "approved A", do not change it again.
5. **Cuts:** trim the lead, remove 0.12 s from the middle of natural pauses, keep total under 60 s (target 59.7).
   Map every scene time through the cut map (the build script's `f(t)`).
6. **B-roll:** product-only clips, every range inside its product run (0.1 s margin), product centred (`center`), `h_frac` below 1 for
   wide shots, `headroom` for top text. Look at frames of every shot (first and last 0.3 s too) before rendering.
7. **Sound:** soft SFX (low-passed, -22 to -28 dB), generated music bed from `scripts/make_music.py` at -30 dB, ducked under the
   voice, loudnorm -14 LUFS. Defaults are in the presets (`bgm_db -30`, `sfx_db`).
8. **Verify before sending:** length under 60 s, loudness near -14 LUFS, 18+ frames including each transition, transcribe the
   final audio and compare with the script. Then send, with an honest list of caveats.
9. Real-world facts to tell the user afterwards: 1080p heads look soft full-screen, music and SFX are synthesised, and spec
   items that came from the user's script rather than the spec sheet.

## 11. B-roll library from many long videos (bulk method)

Used for the 17-video Drive folder (one video there was the Moto G47 footage already used: skip a file whose duration equals
an earlier one). Library files: `reference/broll-library/NN.json` (time ranges in the source video, no media in the repo).

1. Download each video (`gdown`, one at a time; `gdown --folder` lists the files, the folder download itself is slow).
2. `scripts/broll_scan.py video.mp4 scan/NN`: finds shots, guesses which picture is the host (the picture that fills most of the
   video; it prints the guess) and writes contact sheets with one tile per shot (`#number start-end hostscore`). Host shots (score above
   0.8) are left out of the sheets; check them once with `--only-host` if the guess looks wrong.
3. LOOK at every sheet and write the numbers of the shots that show only the phone, large, with no person, face or other brand. Reject:
   host in a corner window, camera-sample photos with people, screens showing a face, other phones, spec posters and graphics that
   are not the product, another creator's credit captions ("Credits: ..."), intro and logo animations, CGI animations of parts.
   Mark shots with burned-in text (spec numbers, battery number) so they are only used where the user's own card does not clash.
   Comparison videos: label each shot by phone (one phone, or both together); a "both phones" shot is only used for comparison scripts.
4. `scripts/broll_catalogue.py scan/NN "<numbers>" --video video.mp4 --text "<numbers>"`: trims 0.15 s off both ends, drops clips
   shorter than 0.8 s, flags hidden cuts and host look-alikes and writes `check_strips.jpg`. LOOK at the strips of every flagged
   clip (five frames each) before the clip is used. In the 17-video run the only flags were fast hand motion and zoom animations; no host.
5. Cost: scanning a 15-minute video takes about 3 minutes on 4 cores; run two at a time.
6. Clips are used in the edit with `file` + `ss` (start in the source) + `center` (measure it) exactly as in section 8.

## Limits

- A hero shot wider than the frame (box plus phone) may lose a little at the sides.
- Cards are drawn flat: no background blur behind the glass, no 3D text orbiting a product,
  callout lines only through `scripts/hero.py`, no handwriting-style write-on, no cursor or sparkles on the subscribe card.
- Sheet badges are generic seals or the user's own PNGs; store and brand logos are not bundled.
- Fonts are Poppins, Google Sans, Instrument Sans, Playfair Display and Lilita One (Latin only). Reference fonts and colours were matched by eye.

## Rules added from the Moto G77 edit
- Any landscape smartphone/device B-roll clip goes in split-screen (`split_top`), never full-screen.
- Always verify the product is centred in every B-roll shot with a grid overlay and set `center` per shot.
- Hook card on a single line when asked ("MOTO G77 REVIEW"); one mint spec-card style, same font/position within a video.
- Closing sheet of every phone video: PriceOye badge plus the badge of the brand if there is one in `reference/brand-badges/` (Motorola videos always both: `motorola_badge.png`). Edge 70 Neo went out without the Motorola badge first: look at the badges before the render.
- `honor_badge.png` (black circle, open white ring with a diagonal gap) is correct: it is the "Honor Ring", Honor's logo since 23 July 2026. Do not replace it with the old word mark.
- Send the user a 720p compressed copy (~7-9 MB).
- Cards on full-face frames always go below the chin (y about .75-.79); never over the chin/face.
- Circle crop: measure the face centre per video (it shifts between recordings) and set `circle.cx_px/cy_px` so the face sits in the middle of the circle.
- End-sheet product image: use the user's white-background photo (back+front) for that phone.
- Landscape device clip in full-screen shows the phone cut in half (seen in Honor "Snapdragon 8 Elite Extreme" gaming shot). Landscape device clips ALWAYS go in split-screen (`split_top`), no exceptions.
- Short one-line cards in split-screen (e.g. "Display 10/10") go in the gap between the B-roll window and the talking-head window (y about .50), not on top of the B-roll window.
- Multi-line cards: if the text also fits well in 2 lines, use 2 lines instead of 3; keep 3 lines only when the 2-line version looks worse.
- Approved videos (Honor, Moto G77, Moto G 5G 2025) are not re-edited for these notes; they apply from the next video on.

## Standing rules from the user (December 2026; these win over anything above)
- **No human except the user, anywhere.** No clip, photo, camera sample, screen content, thumbnail, transition frame or
  reflection may show another person: no face, no body, no silhouette. The only person ever on screen is the user, in their own
  talking-head footage. If a clip has a person in even one frame, trim that part or drop the clip. Check first/last 0.3 s too.
- Hands: a shot with only a hand holding or using the phone is fine (confirmed by the user). The phone stays large and centred;
  no face, body or shoulder behind the hand.
- **All nine reference styles are liked; rotate them.** The user makes several videos a day, so two videos in a row must not share
  the same look. Do not repeat the same small pill for every spec: use at least three different designs in one video, chosen by topic.
- When a spec has no clean human-free clip, make the shot from the phone photo with `scripts/hero.py` (example:
  `reference/hero-example.json`; output clips are ordinary full-screen b-roll, without a second card on top):

| Reference | Design | How |
|---|---|---|
| budget phones 15K-60K | price text, tag + progress bar, sheet | `price`, `tag`, `product`, `sheet` cards |
| Samsung phone | camera lines, battery filling the phone | hero `camera`, `battery` |
| laptop | quiet text, grey pills | `text`, `pill` |
| ColorOS 17 | feature pills that change tint per shot | `pill` with `top`/`bottom` (headline highlight sweep: not built) |
| tablet, "this phone in 2026" | tilted text along the phone, labels around it, word pills | hero `display`, `around`; `words` |
| moto g max | huge text behind the phone, scene-tinted cards | hero `behind`; `spec` with `top`/`bottom` |
| Techiebist | split screen, speaker circle | `split` / `circle` layouts |
| Galaxy Watch | big spec text, price card | `display`, `spec` white |

- Do not send the user through multi-step terminal or GitHub work. For new files ask only for a Google Drive link ("Anyone with the link").
- **Hero shots approved** ("mind blowing"): `scripts/hero.py` + `reference/hero-example.json`, rendered in
  `deliverables/samples/product_styles_sample.mp4`. Keep this look (motion, lighting, lettering); only phone, colours and text change.
- **Camera callouts must land on the right lens.** Before every camera shot find out which lens is main, telephoto and ultrawide
  (maker's page, reviews, the user's spec sheet) and put the line's dot on the centre of that lens; never on the flash, a ring, a
  logo or empty space. Measure the lens centres on an enlarged crop of the photo and use `via` to go around another lens. If the
  position cannot be confirmed, still put the dot on a real lens (main on top) and tell the user it is unconfirmed. Look at a frame.
  Vivo V80: two large lenses at the left (50MP main, 50MP telephoto; order NOT confirmed, main drawn on top), small lens = 8MP
  ultrawide by size.
- **Final approval of the style sample** (user: "everything is perfect"): the visuals, the corrected camera callouts and the sound of
  `deliverables/samples/product_styles_sample.mp4` are the standard. Do not restyle them.
- **Approved sound recipe** ("cool, not disturbing at all"): one soft `whoosh` at -14 dB per scene change, starting 30 ms before the cut,
  no other effects on hero shots; ambient bed from `scripts/make_music.py`, at -8 dB in the sample because it has no voice. Under a
  voice keep the bed at -30 dB, ducked (section 10), and keep effects at or below these levels.
- **Landscape A-roll must not look zoomed in** (user dislikes the 1.78x full-screen crop). Never fill 9:16 with the speaker. Use the layouts of
  `reference/bulk-builds/oneplus_16/build.py`: `stage` (speaker panel in the lower 60%, 1.09x, headline/product above), `split` (0.8x), `circle`,
  or graphics only. Small punch-ins up to 0.06 are fine. Cut every pause.
- **Always send storyboard screens of every scene before the final render** and wait for the user's OK.
- Look for the maker's own launch page first: it has clean HD product pictures (skip those with people).
- **Speaker frame (user's reference picture):** the full-width speaker scenes use `stage` of the OnePlus 16 build: rounded blue frame in the lower half,
  background only inside it, the head comes out over the top edge (`scripts/matte.py` cuts the head out). The two-window split stays as it is ("perfect").
- **Captions of a split screen sit between the two windows** (centre y about 967 of 1920), not inside the upper window.
- **Brand colour: lime `#CAF23E`** (read from the user's own picture), with near-black `#111111` and white. It is the accent in every video: speaker frame,
  pills, key words, callout lines, ticks. On light backgrounds lime is a fill with black text, never lime text; on a lime background the speaker frame is
  black. This replaces the "different accent colour per video" rule; vary layouts, backgrounds and product colours instead. OnePlus, OPPO etc. logos keep their colours.
- **Callout lines: plain brand lime only, no black (or any other) outline** (user, OnePlus 16). About 10 px wide so they stay visible on light backgrounds.
- Check maker's sample photos at full size for tiny people and camera watermarks before using them (both were in one OnePlus 16 lake photo).
- **Price note only on the closing price sheet:** "Price waqt ke sath change ho sakti hai", small, under the price (`sheet` cards add it by themselves,
  field `note`). Do NOT put it in the price scene inside the video: the user tried it and found it crowded.
- **Background: replace it** when the room looks untidy or has writing/posters (user, 24 Dec 2026): `scripts/short.py` cuts the speaker out and puts a studio
  wall behind them. **Show only the shirt, never the shalwar / lap**: the frame ends at the chest.
- **Retakes:** the user repeats words and restarts sentences. Transcribe every speech run separately, keep the last complete sentence, drop fragments,
  false starts and doubled words. One raw file can hold several videos: split it by topic.
- `scripts/short.py` is the current engine (vertical recordings, one folder per video, `scenes.py`); example `reference/bulk-builds/batch_dec24/`.
- The user's scripts are sourced from ProPakistani, 9to5Mac, Android Authority and PhoneWorld; check facts and pictures there and on the makers' pages.
- **Colour of the user's vertical recordings (24 Dec 2026, approved: "perfect"):** many come out washed out (milky hair, face and shirt; not caused by compression or
  HDR, most likely a smudged lens or light into the lens). Never brighten them. `matte.json` `"tone": 1` + `python short.py grade` = hair real black, shirt full colour,
  own soft curve for the skin, less yellow (`scripts/grade.py`, tone 1; tones 2 and 3 are too pale). `"tone": 0` for the recordings where the plain grade was already liked
  (iOS 27.3.1, Edge 70 Neo, One UI 9, V80); V80 pink shirt keeps its first look: `"clothes": "soft"`.
- **Cut-out must be perfect (user's explicit wish, do not hurry):** no old wall through the hair, no chair beside ears, neck or jaw, no torn jaw line. `scripts/edges.py` does it.
  Needs `PERSON_MODEL`, `FACE_MODEL` (resnet34.onnx from the release "weights" of github.com/yakhyo/face-parsing; ears, jaw and neck follow its outline, never colour guesses:
  a dark beard and a black chair cannot be told apart by colour) and `short.py plate`. `matte.json`: `"key": 0` for a colourful room behind the hair (iOS 27.3.1).
  Before `matte`: `scripts/precheck.py OUT.jpg 12` (12 moments on lime, head to collar) and `scripts/zoom.py OUT.jpg t1 t2 ..` (recorded frame next to the cut-out). Look at every
  picture: hair above the ears, both ears, jaw, collar, no holes in the face. Lime is the hard test; in the video the ears are in front of the dark wall. Then start the long run.
  `matte` skips the frames of "full" scenes (no speaker there); after changing scenes run it again (render stops with a message). `"ds": 0.4` is enough for the white wall.
  After `matte`: `scripts/matte_check.py DIR OUT.jpg 32` shows 32 moments of the finished cut-out; look at every one (ears, jaw, hair above the ears) before sending a video.
  `scripts/speaker_check.py` (in the video folder) proves that the speaker is there in every frame of his scenes.
  Every frame, not samples: `scripts/ear_check.py DIR` (dark bump of the chair above an ear, light spots beside the hair) and `scripts/jump_check.py DIR` (outline jumps from one frame to the
  next), 10 to 30 s each; look at what they list with `scripts/ear_pairs.py DIR OUT.jpg t1 t2 ..` (original | cut-out, both ears). A few single frames with 5 to 7 px are normal.
  How ears are found (24 December 2026): skin has far more red than blue (0.11 to 0.32), chair, wall, mesh and rim have none, so the colour completes an ear the face model misses in front of the black chair.
  Of an ear that is nearly hidden the model sees only the lower half: the lower ends of both ears tell how much the head is tilted, so where its top must be. Hair only goes inwards on its way down to the ear and a
  strip of hair gets narrower (the back of a chair gets wider); where the chair is right behind the hair, the line of the free hair above goes on to the OUTER edge of the ear, and it may never leave the hair the
  model sees by more than about 25 px. Colourful room (wooden post): `R - 2G + B` of an ear is 0.10 to 0.16, of wood and walls below 0.07; walk from the cheek outwards over the dark sideburn and stop at the first
  clear border, never take the outermost pink dot. New edge code: save difficult moments with `edge_inputs.py`, compare old and new with `edge_compare.py` (frames that were good must stay the same, change below 20),
  then look at 8 to 10 frames IN A ROW at every place `jump_check.py` lists.
  Single pictures do not show flicker: the iOS video looked right in 40 of 40 moments while an ear blinked 226 times (small pieces under a size limit were thrown away). New edge code is tested on 8 to 10 frames
  in a row (`edge_sequence.py`), and `jump_check.py` runs over every finished cut-out BEFORE the video is rendered.
  Order after `matte`: `corner_fix.py DIR` (only for cut-outs made before 25 December 2026), `deglitch.py`, `jump_check.py`, `ear_check.py`, `tone_check.py`, `matte_check.py`, `covered_check.py`; then `render`; then one picture per
  second of the finished file, five frames in full size (hands, neck, labels), loudness, `final_text.py`. Run them one after the other: four jobs at once on this machine make each of them five times slower.
  Corner between beard and light collar: the chair is pure black without any red (brightness below .085, red - blue below 0), the darkest beard always has some red; the jaw line is continued smoothly down to the collar.
  Comparing files frame by frame: jump with `-ss (k - 0.5) / 30` only together with `-vsync 0`, otherwise ffmpeg shows the first frame twice and everything looks one frame early (25 December 2026: nearly "repaired" files that
  were right). When a check says that a whole video is wrong, prove it a second way (decode from frame 0, compare with segs.json) before changing anything.
  A repair must fade in and out with the size of the flaw: the first version switched at a limit and changed single frames (a blink). Test every repair on twelve frames in a row.
  `scripts/tone_check.py DIR` measures the colour of his face five times a second (10 s for a video): it must say "colour steady". On 25 December 2026 it found 15 s of RedMagic with a brighter, yellower face: `matte`
  had used stored model results (`cut_cache`) but the skin mask of another frame. The stored way and the fresh way must give the same colours: after every change of `short.py matte` cut 6 frames both ways and compare.
- **The wall behind him in the videos stays the green slat wall** (user, 24 December 2026: "tum jo pehlay background use kar rahay ho wohi karo, ye main ne aur kaam ke liye design karwaya hai"). The wooden walls below
  were designed for his other work: use them in a video only when he asks for it.
- **Wooden walls (user, 24 December 2026, with a picture of a light slat wall; for his other work, not for the videos):** `PLATE = dict(kind="wood_honey")` in scenes.py: honey-coloured strips (75 %), thin grey felt gaps (25 %), flat daylight. Also
  `wood_honey_angled` (from the side, like the picture), `wood_honey_lime` (with our lime light), `wood_walnut`, `wood_oak`. Pictures of their own in 4K: `scripts/wood_wall.py OUT.jpg 2160 3840 wood_honey`; the green
  wall: `scripts/background_picture.py OUTDIR`. When the user asks for a background as a picture: send vertical and wide in 4K, and one picture with him in front of it.
- **Hands in the picture (24 December 2026):** the cut-out must keep hands whole. `edges.py` makes everything inside the body solid from the chest down (`solid`) and gives raised hands their own rule
  (bare skin that is not face or neck, coming up from the chest), so there are no dark lines, stretched stripes or cut finger tips. Check it: `hand_moments.py` finds the moments with much skin in the
  lower part, `one_moment.py` makes one of them new: look at them full size; the 40-moment check only shows head to collar. Quick tests of edge code: save the inputs of `refine` for one moment and run it alone (1 s instead of 20 s).
- **Side jobs next to a final render:** `nice` is not enough on this machine (every background command has its own processor share); start side jobs with `echo 19 > /proc/self/autogroup`, or better let them
  wait until the finals are done. Finals first.
- **Words of an article on screen:** `scripts/quote.js` makes a white card with the exact words and the place of every word, `MARK` in `reference/bulk-builds/batch_dec24/iphone_20_pro_design/scenes.py`
  paints the lime marker over a phrase; always name the source ("Source: MacRumors"). Concept pictures always get the label "Concept photo". `scripts/page_pictures.js` lists all pictures of a page.
- **Storyboards for new videos:** `stand.py` cuts the speaker out at two good moments of the new recording, `sbreal.py` shows the finished state of every scene with him in it.
- **Real screenshots only (user, 24 December 2026: "why you are not using real pictures or screenshots of iPhone / Samsung UI"):** never draw a phone screen, app, icon or chip yourself when a
  real one exists. Use `scripts/real.py`: `SHOT` (screenshot or photo with bezel, fading bottom, lime marker / ring on the spoken word) and `STEPS` (step guide, one real screen per step). For claims show
  the maker's own page with the sentence marked (Apple security page). Where to find them: support.apple.com (cdsassets.apple.com, names like ios-27-iphone-17-pro-settings-..), Rogers device guides
  (real iPhone and Galaxy screens for every step, images at content.sds.modeaondemand.com, needs a rogers.com referer), samsung.com support pages, developer.samsung.com/one-ui-beta, newsrooms, review
  sites (crop out their logo, credit them). Not usable: AI-made "screenshots" of blog sites, pictures with faces (profile photos, wallpapers with people). Sources of a batch go into SOURCES.md and as
  a credit line into the video description. Example: `reference/bulk-builds/batch_dec24/ios_27_3_1/scenes.py`.
- **Blur personal details (user, 24 December 2026: "if there will be email or specific detail of someone must blur them"):** in every screenshot, photo and clip blur e-mail addresses, names and photos of
  people, phone numbers, account, order, IMEI and serial numbers, Wi-Fi names and passwords, addresses, maps with a home position, chat texts and licence plates. `scripts/blur_details.py PICTURE x0,y0,x1,y1 ..`
  (averages the text away, soft border, keeps the original outside of `a/`; originals never go into the repo). Open every new screenshot enlarged before it is used: small Wi-Fi names in a Quick Panel count too.
  Names that belong to the topic (phone, app, company, the network operator in the status bar) stay.
- **Send a batch together (user, 24 December 2026: "send me all videos once, no need to rush, I want quality with perfection"):** do not send finished videos one by one. Check all, then
  send all in one message.
- **Before the long run, always:** `scripts/timing_check.py` (no scene may start with an empty graphics area, nothing shorter than 0.75 s to read, something new at least every 3.2 s) and
  `scripts/layout_check.py OUT.jpg [scenes]` (every scene at its start and end, quick, no model; `STANDIN=` cut-out picture of the speaker). Look at every scene.
- **Pictures:** crop empty borders so the phone is big, show at most 1.1x of its real pixels, the opening scene shows the phone itself. No pop-up messages, account numbers or other
  dirt inside screenshots (take a clean frame of the maker's clip or repair it). Lists (`CHECK`) have one text size and stand in the middle of the screen.
- A caption must say what the voice says (voice "20 se 100%" is not "Full charge").
- **Selfie recordings are mirrored:** shirt logos read backwards ("adidas"). Flip the speaker horizontally (`"flip": 1` in matte.json); check any writing on the shirt.

- **Chat replies to the user are in simple English** (asked for on 24 December 2026). On-screen text and scripts in the videos stay in Roman Urdu.

## Voice-over videos without the speaker (iPhone Myths, 25 December 2026)
One long recording with several voice-overs, article links and scripts; no talking head. Engine: `scripts/vo.py` (scenes in seconds of the finished voice), example: `examples/iphone-myths/`.
1. **Voice first, one sample for approval.** Transcribe the recording, keep the last complete take of every sentence. `scripts/voice.py` = setting A ("Use voice A", approved for this microphone and room): bass out below 75 Hz,
   -3.5 dB at 330 Hz, +2 dB at 1.7 kHz, +3.5 dB at 4.2 kHz, own de-esser, soft compression, -14 LUFS. Same setting for everything recorded in the same place.
2. **Then `scripts/breath.py`**: every breath, pause, click and bump out (user: "breath, spacing, pauses, silences: cut them all"). Do it BEFORE the scenes are written; when it is done later, `warp.json` in the video folder
   lets the engine move pictures and texts with the shortened voice. Transcribe every joint: a start of a sentence said twice ("ais ka / aisa bilkul nahi hai") is hidden in the transcript of the whole file.
3. **Pictures:** real screens (Apple guide pictures: crop Apple's blue pointer lines and brackets away), exact sentences of the source as white cards with the lime marker (`quote.js`, `QUOTE`), product and article photos (logo corners cropped),
   and where nothing real exists our own motion graphics: batteries, speed meters, bars in true proportion, clocks, switches, shields, water, heat, icons on tiles (`icons/`, Phosphor, MIT licence). An Android phone never stands for an iPhone.
4. **Every scene** starts with something visible (the engine moves the first part to the start), says the same as the voice at that moment, changes something at least every 1.5 to 2 s; titles below y 270 (the series tag is at 165);
   stamps at most 140 for ten letters; opening card (`SERIES`) and question with "Comment mein batana" (`ASK`) are the same in the whole series.
5. **Before sending:** stills at the start and the end of every scene, contact sheet every 1.5 s of the finished file, loudness, transcript.
6. **Room with echo** (26 December 2026, approved: "OK"): remove the echo BEFORE setting A. `audio-separator` (own venv, CPU) with `dereverb_mel_band_roformer_mono_anvuew.ckpt` on the whole recording (`--chunk_duration 180`, about 2.7 times its length on 4 cores; one process at a time), then `voice.py`, then `breath.py`.
   Listen for a sentence started twice INSIDE a take ("jo aap, jo app aap"): the transcript of the finished voice shows it.
7. **Other series:** `SERIES(.., name="ANDROID MYTHS")`; `EARLY(SCENES)` as last line of scenes.py (the main icon comes in with the scene). Animated graphics made for this: `FACE3D`, `FRAME`, `APER`, `SLIDER`, `USB`, `COPY`.
9. **Background music** (user, 26 December 2026: "add background music too, light"): the old pad at -30 dB could not be heard at all. `scripts/music2.py` makes an own light track (soft beat, bass, keys, plucked melody; moods iphone / android / windows / tips, chosen from TAG, or `MUSIC = ".."` in scenes.py),
   `vo.py` mixes it about 12 dB under the voice (`MUSIC_DB = -7`; 18 dB under was still too low for the user, the voice sounded too loud on top), ducking only 1.35:1. Little below 150 Hz: a phone speaker cannot play it. To change only the sound: `vo.py sound final.mp4` (picture stays identical). The voice itself is not changed.
10. **Countries = flags** (user, 26 December 2026: "Use country flags instead of just country names"): a big real flag with the name small under it, on the globe pins, on labels and in 2D (`FLAG("cn", x, y, w)`). "How is it made" videos: real 3D (`scripts/3d/`, see its README).
11. **3D shots: text never covers a flag or the object**: on globes the text goes to the bottom, for a standing phone one pill above and one below. Shot length = length of its sentence. Test all texts first with still pictures as stand-in clips, then render.
12. **A picture must fit the sentence in every detail**: "700 dollar phone" = a phone that really costs about that, not the most expensive one; government = public building icon, not a house.
13. **Finished voice is heard again by the computer** (`scripts/checkv.py`) and compared with the planned words before sending: no word missing, none double.
14. **Live device** (approved by the user, 26 December 2026: "Style approved"): videos about a feature or setting show a realistic device whose own screens run and are tapped in time with the voice: light background, device in the middle, bold Roman Urdu text below with lime boxes, step number, 4 progress bars on top. iPhone, Apple Watch, Galaxy Watch, Windows PC, Samsung Galaxy, Mac and the app WhatsApp are built (`scripts/device/`, see its README). Always the newest model and software, touches at human speed, every touch visible. Two new editing looks, "premium" and "cinematic" (`scripts/device/looks/`), replace the old lime-box look; "premium" is approved as the style of all faceless tips and settings videos, not of talking-head videos, (model: `examples/live-device/whatsapp_3_features_premium_look.js`). **Final looks since 27 December 2026:** with a voice use `scripts/device/looks/voiced.sh` (`faceless` with our lime, or `talking_head`), see scripts/device/README.md; the visible area of the apps (y 220 to 1500) is checked in every video.
8. **Zoomed real screens:** `COVER("dark")` directly after `PHONE(..)` = soft edge under the series tag and the label. Measure the boxes for `ring` in the pixels of the picture itself (a still of every ring before rendering: the first ones sat half a line too low).
   Arrows and coloured boxes of other websites are painted out (inpaint), then our own lime mark is used. A picture that shows ANOTHER switch or a NEW phone for an "old phone" is wrong: use a graphic instead. Check what an icon really shows (Phosphor "table" is a spreadsheet, not furniture).
