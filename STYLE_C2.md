# STYLE C2 — the "low-poly night city" look (Origin Story ep1, 29/11)

Arthur (29/11): "the video is excellent". He wants **every account** to copy this exact style (characters, sets, panels, captions, intro, sound, editing pace), each with its own concept and story.
For compte 1 ("In this town…", Otto): keep YOUR concept and story, but rebuild it with this style. Read this whole file, look at every image in `style_c2/`, then reuse the code in `eps/c2_ep01_youtube/`.

## 0. Look at these images first (Read each one)
| file | what it shows |
|---|---|
| `style_c2/reference_buildwithmathias.png` | Arthur's original reference (TikTok @buildwithmathias). The target look. |
| `style_c2/shots_all_ep1.jpg` | **The finished ep1: 50 frames, 1 every 1.8 s.** Pacing, framing, panels and captions all in one image. |
| `style_c2/shots_style.png` | 6 full frames: characters + holo panels + chips. |
| `style_c2/characters_vs_reference.png` | Reference character crops (match this face style). |
| `style_c2/character_closeup_arthur.png` | Close-up of a person built with person.py (Arthur himself, 1080x1080). |
| `style_c2/sets_overview.png` | The 6 sets: office at night, pizzeria outside, pizzeria inside, zoo by day, tech campus at night, party. |
| `style_c2/title_intro.png` | Title intro: words slam in one by one. |
| `style_c2/frames_final_captions.jpg` | Final frames with captions burned in. |
Final video: `kx7-media/c2_v20261129.mp4`. YouTube: https://www.youtube.com/watch?v=5vJRvYCoTZA

## 1. The style in one paragraph
Faceted **low-poly 3D** people (sculpted head with jaw, cheekbones and wedge nose, big head, chunky faceted hair, boxy hands, muted dark clothes). Dark **navy night** mood with a **warm key light** on faces from front-left and a deep blue city full of lit windows behind huge windows. Floating **holographic UI panels** (dark translucent navy, thin bright cyan border with glow, small caps header row, a light beam down to the subject). A **chips row** of small badges at the top. **Word-by-word captions** in the lower part. **About 50 cuts in 90 s**, and the camera always moves. Opening: the **title read by a hype announcer**, with each word slamming in, a BOOM, a shake and a flash.

## 2. Code (everything is in `eps/c2_ep01_youtube/`)
| file | role |
|---|---|
| `cvx.py` | Patches the r3 renderer with a faceted convex-polyhedron primitive (`S.rs.cvx`) and a sharp box (`S.rs.pbox`). Import before anything else (c2lib does it). |
| `person.py` | **The characters.** `person(S, nm, pos, yaw, P, mouth, blink, look, smile, brow, eyes)`. Cast entries live in `CAST` (see §3). |
| `c2lib.py` | `blocky()` (= person), poses (REST, TALK, SHRUG, POINT, CHEER, FACEPALM, SHOCK, SLUMP, TYPE, FILM, HOLD_UP, THINK, wave(t), talkp(t)), pose helpers pz/pmix/padd/idle/walkp/keyp, NIGHT env + `night_light`, the 2D UI (`holo`, `card`, `beam_cone`, `chips`, `bubble`, `tag`), colours (CYAN, NAVY, GRN, RED, PINK, YEL, ORG) and fonts (Montserrat ExtraBold + Inter). |
| `sets_c2.py` + `SETS_API.md` | **The sets** (§4) plus props (CRT/LCD monitors with live screens, keyboard, mug, pizza box, plants, red mascot, chairs, car, trees, palms, rocks, buildings with lit windows). `scene2(cam, env)` builds the scene with the right lights. `CAMS[set][key]` holds ready-made cameras. |
| `cshots.py` | The episode: one function per narration block `sNN`, each split into sub-shots with `sub(lt, cuts)`. Has the helpers `cam()` (eased path + handheld float), `orbit()`, `gest()` (springy keyed gestures), `walk_in()`, `guy()` (character + idle + blink + lip-sync), `pan_big()`/`pan_rows()` (panel layouts), `monitor()`/`paint_tex()` (screen inserts), `flash()`, `shakexy()`. **Copy its structure.** |
| `gsfx_c2.py` | Synthesized SFX on events (title BOOMs from `title_words.json`, whooshes on cuts, pops on panels, dings, ka-ching, crickets, birds...). |
| `subs_c2.py` + `finish_c2.sh` | Captions + final mix. `run_c2.sh` = render (2 workers, resumable) → sfx → finish. |
| `peek.py` | `RSCALE=.5 python3 peek.py t1 t2 ...` → `/tmp/peek.png` in true colours. (sheet.py swaps red/blue, so don't judge colours with it.) |
| `pipeline/c2_new_ep.sh NN` | Builds a fresh work dir `/home/claude/c2eNN` from this template. |

## 3. Characters (person.py) — the most important part
- Build: icosphere-like faceted head (`head_points`, `jaw`, chin), wedge nose, ears, eyelids, white eyes with dark pupils, brows, mouth shapes (talk / smile / frown / shocked "O"). Big head: scale ≈1.27 relative to the body. Neck, faceted torso with collar, tapered limbs (`_tbox`), belt and buckle, shoes with soles, hands = palm block + thumb.
- A cast entry: `CAST['name'] = dict(skin, hair, top, pants, shoes, glasses=True/False, hairstyle='curly'|'wavy'|'spiky'|'slick'|'long', detail='hoodie'|'zip'|'crew'|'polo', beard=None|'stubble'|'goatee'|'full', bcol, tie=None|'#hex', h=height scale, w=width scale, jaw, seed)`.
- Palette: muted and dark (navy #1e2742, maroon #4a2a36, slate #34405e, grey #7b7d82), natural skins (#d9ac94 … #f0c8a4), real hair colours. **No bright flat colours**: the warm light does the work.
- Each character must have a distinct silhouette: hair shape, glasses, beard, clothes colour, height.
- Characters are ~3.2 tall including hair (the sets doc says 2.75; frame for 3.2).
- Animate everything: `idle()` breathing is always on, `blink()` is auto, lip-sync is `mouth()` from voice.wav for whoever is talking, gestures land on keywords with `gest()` springs (overshoot), and walk cycles use `walkp`.
- **For compte 1 (Otto):** add Otto to CAST with his identity (round glasses, green beanie, orange pompom). person.py has no hats yet, so add a `hat='beanie'` option. Build it the same way as the hair: a faceted dome (`hull` of points slightly bigger than the top of the head), a folded rim band, and a faceted ball for the pompom. Do the same for Mia, Lou, Mrs. Pepper, Timmy… Keep their recognisable colours, but muted.

## 4. Sets (sets_c2.py) — always dense, never empty
- Night interiors: a huge window with dark mullions, a layered city behind it (blinking windows, traffic streaks, plane light), CRT screens with live content, desk clutter (keyboard, mug, papers, pizza boxes), plant, shelf, poster, warm desk lamp, rug, and the small **red mascot** on a desk (original design). `fg_desk=True` adds a foreground desk with a big mascot, like the reference framing.
- Other sets follow the same rules: chunky low-poly, lots of props, animated details (neon flicker, oven fire, confetti), and a cheerful saturated palette for daytime outdoors.
- New concept, new sets: write them in the same style in a sets module (one function per set, with its own ground fn and `CAMS` entries). Background objects stay `no_cast` so renders stay fast.

## 5. Light and grade
- `NIGHT = dict(sky=('#070b22','#1a2558'), sun=(-.62,.5,.6), sun_col='#ffd2a8', amb_col='#5a6ab8')` + `night_light(S)`: warm key from front-left so the facets read, cool navy fill. Big set pieces do not cast shadows on faces (`big_no_cast`).
- Day sets use DAY2 + `day_light`. Final frame: `sat(img, 1.12)`, light depth of field (`dof=(focus, .08)`).

## 6. Camera and editing (Arthur: "it has to move, more different shots")
- **About 50 sub-shots in 90 s (≈1.7 s each)**. Each narration block is split into 2–4 angles: close-up face, over-the-shoulder, low angle, high angle, insert on a monitor or prop, wide establishing shot, reaction shot, point-of-view through a viewfinder.
- The camera moves 100 % of the time (push-in, orbit, dolly, crane) and always has the `cam()` handheld float. Cuts use whip or zoom-punch transitions (TRANS) with a whoosh.
- Show what the words say, at the exact word (`Wd(shot, 'word')`): props in hands, screens showing the website or ad, counters ticking up.

## 7. Holo panels, chips, bubbles (c2lib)
- `holo(img, S, anchor3d, draw_fn, size=(600,300), k=appear 0..1)`: panel 85–90 % of the frame width, dark translucent navy (alpha .86), 2.2 px cyan border + glow, a trapezoid **light beam** with dust motes down to the subject, and a pop-in with overshoot. Keep it below `TOP_SAFE = 215` px.
- Layouts: `pan_big(header, BIG VALUE, sub, right-pill)` for numbers and names, and `pan_rows(header, rows)` for lists. Header = small caps label + a coloured dot on the left + a pill on the right. Content: big Montserrat ExtraBold values, waveform capsule bars, counters, mini UI mock-ups (video player, ad, calendar).
- `chips([('TEXT', colour), ...])`: a row of rounded badges at the top (y≈165) with a round icon, used for running facts (date, numbers, status).
- `bubble()` for spoken lines and short reactions ("OUCH.", "KNOCK KNOCK").
- Colours: CYAN for neutral, GRN for good, RED for bad, YEL for highlight, PINK for love/fun.

## 8. Title intro (shot s00, 0 → ~2.1 s)
- Hype announcer **"Ed – Late Night Announcer" `dHd5gvgSOzSfduK4CvEg`**, eleven_v4, 1 take, text `[excited][shouting] <TITLE>?!`. Trim the silences → `title.wav`, then 0.17 s gap → narration.
- Measure each word onset → `TITLE_T` / `title_words.json`. Each word **slams in** on its onset (scale overshoot, shake, white flash, chromatic split). Earlier words stay on screen, the background is darkened, YOUTUBE (the key word) is in red.
- SFX: a sub BOOM + punch + whoosh on every word, a shimmer on the last one.

## 9. Captions (Arthur 28/11: "like my Black Friday video")
Word by word, white with a dark stroke, **keywords in yellow**, small pop, at the bottom. Settings: `SUBS_FS=64 SUBS_Y=.80 SUBS_KEYCOL=1 SUBS_KEYS=...` (subs_c2.py, called by finish_c2.sh).

## 10. Voice, music, sound
- Narration: "little guy" voice `fBD19tfE58bkETeiwUoC`, eleven_v4, 1 take, `prep_voice.py 1.08`, `align5.py`, ~220 words ≈ 88 s.
- Music: **Arthur's track `assets/c2_music.mp3`** (compte 2's series music). Compte 1 should pick its own track with Arthur. In the mix: volume .22, ducked under the voice (sidechain), fade-out at the end, loudnorm −14 LUFS.
- SFX on every visible event (gsfx_c2.py).

## 11. How the good result was reached (lessons, 28/11)
1. The first version was rejected ("ça ne ressemble pas", "pas assez affiné"): cube characters and wide static three-shots.
2. What fixed it: **one agent dedicated to characters, shots and panels, and one agent dedicated only to sets**. Both crop-and-compare against the reference again and again, and test a single character close-up next to the reference before rolling it out.
3. Arthur then asked for: more motion, more different shots, more detailed characters while staying in the style, a more explosive intro, his own music, and captions like his Black Friday video.
4. Render: ~2.1 s/frame at RSCALE .75 → ~75 min for 90 s on 2 CPUs. **Keep the session alive** with foreground sleep loops, because background jobs die when the turn ends. Re-run run_c2.sh if segments are missing (it resumes).

## 12. Compte 1 (In this town) in this style — done 29/11 (ep12 "Advent calendar")
- Sources: `eps/ep12_c2/` (cshots.py = 14 shots, ~50 sub-shots). New in the template: `person.py` now has `hat='beanie'` (hatcol, pomcol), `glasses='round'`, and the CAST entries otto, mia, lou, pepper, bob. `town.py` = Christmas sets (`xmas_room` with the giant advent calendar + door 25, `xmas_street` with snowy houses, lights, tree), `tinsel_hand`, `scarf_wrap`, `town_ground`.
- Title: Ed announcer "[excited][shouting] IN THIS TOWN?!" (34 credits), title_words.json = [0.08, 0.42, 0.79]. Narration voice reused from ep12_3d (no new narration credits). Music: compte 1 track `assets/bg_music.mp3`.
- Panels at the top of close-ups: anchor the holo on `HT(nm, p)` (above the head), not the head centre, or the panel hides the eyes. `cuc()` close-ups use ty=.32 so there is room above the head.
- Gotcha: `pipeline/c2_new_ep.sh` runs two seds that can turn `/home/claude/c2e12` into `/home/claude/c2e122` in grender.py/shadow.py. After running it: `sed -i 's#/home/claude/c2e122#/home/claude/c2e12#g' *.py *.sh`.

## 13. Characters v2 (expressive), 29/11
Arthur asked for "des personnages un peu plus expressifs, plus de textures, qui puissent réaliser plus de mouvements, que ce soit moins des bâtons". `person.py` and `c2lib.py` in `eps/c2_ep01_youtube/` are now v2. They use the same API and the same low-poly faceted look, and every older shot still renders (checked on ep1 and ep2). See `style_c2/characters_v2_expressions.png` (12 expressions, 6 body poses, 6 hand shapes) and `style_c2/characters_v2_before_after.png`.
- **Body:** the limbs are shaped faceted segments (bicep/calf bulge) with deltoid, elbow and knee blocks, and a cuff and hem. The torso has 3 parts: pelvis (pockets, fly, belt + buckle when tucked), belly and chest. Traps run from the neck to the shoulders. There are fold planes and side seams, mitten hands (palm + finger blocks + thumb), and shoes with a sole, a bending toe, laces and a collar. Every cloth facet gets a small colour jitter (texture, still flat-shaded). Skin is darker under the chin, and the head can blush.
- **New cast keys (all optional):** `pattern='stripes'|'checks'` + `pcol` (+ `pper` period) for patterned tops; `sleeves='rolled'` (skin forearms + rolled band); `trim` (collar/cuff colour); `tuck=True/False` (belt visible; default False for hoodie/zip/crew); `belt`; `belly` (1.0 = normal, 1.25 = round); `eyecol`.
- **New pose keys (all optional, mixable with pmix/padd/gest):**
  `handL/handR` = `'relax'|'open'|'fist'|'point'|'thumbs'|'grab'|'flat'|'claw'` (or a 4-tuple: curl, index curl, thumb mode 0-3, spread; pmix blends shapes smoothly). If you leave it out, the hand is chosen from the arm: a raised arm gets an open hand.
  `wristL/wristR=(pitch, twist)` · `shrug` (float or (L, R); −0.5 = drooping shoulders, 1 = full shrug; raising an arm high lifts its shoulder automatically) · `twist` (chest yaw vs hips: use it for counter-rotation) · `torso=(bend, side)` now bends over 3 segments · `squash` (+ squash / − stretch, keeps the feet planted) · `lean=(fwd, side)` (whole body tilts from the feet) · `footL/footR=(ankle, toe)` · `hair=(x, y)` (sway of hair, hoodie strings and tie).
- **Face:** `person(..., expr='happy'|'laugh'|'sad'|'angry'|'shock'|'smug'|'scared'|'think'|'sceptic'|'tired'|'excited'|'nervous'|'love'|'determined')` sets brows, lids, eyes, mouth shape and cheeks in one go. Any explicit arg overrides it: `smile` (−1..1), `brow` (height), `browtilt` (+ sad/worried, − angry), `browLR=(dl, dr)` (asymmetry: one raised brow), `lid` (0..1 upper lid), `eyes='normal'|'wide'|'squint'|'happy'|'closed'`, `look=(x, y)` pupils, `mshape='auto'|'open'|'laugh'|'O'|'grit'|'smirk'|'frown'|'smile'|'flat'|'wavy'`, `blush`, `cheek`. `mouth` (lip-sync) still drives the opening, and the width breathes over time like visemes. The old calls (`smile=1`, `eyes='wide'`, `brow=-.6`) map onto the new face: wide eyes raise the brows, and a negative brow means an angry tilt.
- **c2lib:** the old pose names (TALK, SHRUG, POINT, CHEER, FACEPALM, SHOCK, SLUMP, TYPE, FILM, HOLD_UP, THINK, WAVE, wave(t), talkp(t)) are now asymmetric, with hands, shrug, twist and lean. New poses: `THUMBS, FISTPUMP, ARMS_CROSSED, HANDS_HIPS, SCARED`. `idle()` breathes (shoulders) and sways the hair. `walkp()` has heel/toe roll, counter-twist and hair bounce. Helpers:
  - `gesta(t, keys)` = gest() with **anticipation** (a small move the other way before each key, then a spring overshoot).
  - `follow(fn, t, lag=.07)` = **overlap / follow-through**: forearms, wrists and hair trail behind `fn(t)`. Example: `P = follow(lambda u: gesta(u, keys), lt)`.
  - `bounce(t, f=2)` (happy hop: bob + squash + knees) and `jump(t, t0, dur=.7, h=.7)` (crouch → stretch in the air → squash on landing). Use them with `padd(pose, ...)`.
  - `look_at(head_pos, target)` returns a `head=` tuple.
- **For maximum expressiveness in shots:** (1) always give an `expr` that matches the line, and change it on the keyword (laugh on the punchline, shock on the number). (2) Build gestures with `gesta` + `follow` instead of plain `gest`. (3) Give every pose a line of action: add `twist`, `lean`, `torso` side bend and asymmetric `shrug`, and never leave both arms the same. (4) Use hands: `point` at the panel, `thumbs`, `fist` on wins, `open` palms when explaining. (5) Use squash/stretch on big beats (`jump`, `bounce`, `squash=-.06` on CHEER). (6) Use `look=` so the pupils find the panel or the other character before the head turns.
- **Cost:** a typical 2–3 character shot at RSCALE .75 went from 1.39 to 1.59 s/frame on ep2 frames and from 2.07 to 2.17 s/frame on ep1 night-city frames (max 2.31), so it is within the 2.6 s budget. A person is about 130 prims.
