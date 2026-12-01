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
| `style_c2/lighting_v3_before_after.jpg` | **Lighting v3 (30/11)**: the same frames before and after, plus the 4 new v3 sets (§14). |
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
- **Since 30/11 the lighting is v3 (§14):** rim light, practical lights, beams, haze and a filmic grade. Read §14 before building sets.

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

## 14. Sets & lighting v3 (30/11)
Arthur (30/11): "améliore le décor et les lumières, je veux que ce soit beaucoup plus beau". What made the old frames look flat and cheap:
- One directional key plus a strong flat ambient (key/fill ratio about 1.3), so nothing fell into shadow.
- Lamps, neons and screens were emissive but lit nothing around them.
- The walls behind people were as bright as the faces (orange on orange in warm sets).
- No depth: no haze and no light falloff.
- A plain sky, and a grade that only added saturation.

See `style_c2/lighting_v3_before_after.jpg`: the top rows show the same frames as before (left) and v3 (right) at RSCALE 1.0, and the bottom row shows the 4 new v3 sets.

**What changed.** It is all automatic: `c2lib` imports `light3.py`, which patches `Scene.finish`. Every `out(S, ground, dof=...)` call gets the new lighting, including old shots and sets.
- **A look per scene**, detected from the env sky: `night` (NIGHT, NIGHT_STREET, NIGHT_CAMPUS, VAULT), `warm` (WARM_INT), `hall` (HALL), `dusk` (DUSK), `day` (DAY2, TROPIC, ALPINE). Force one with `S.look = 'warm'`, or tweak it with `S.look = dict(base='night', rim=('#ff6ad0', 1.4), bg=.5)`. The keys are in `light3.LOOKS`.
- **Rim / back light** from behind the subject: cool blue at night and indoors, warm at dusk and by day. It only lights the near plane, so silhouettes separate from the background, as in the reference.
- **Key pool:**
  - The key is a big soft spot on the subject zone (`spot`).
  - Upper walls get darker (`top`).
  - Far geometry that does not glow falls off (`bg`).
  - Faces are the brightest thing in the frame. The fill is tinted cool (`fillc`), which gives warm faces and cool shadows.
- **Practical lights:** every emissive prop (desk lamp, neon, screen, fire, bulb) becomes a point light automatically. The 4 strongest near the camera are kept. Add your own with `add_light(S, pos, col, k=1, r=3)`.
- **Light beams:** `add_beam(S, p0, p1, r0, r1, col, k)` draws a soft volumetric cone (lamp cone, window shaft, projector, sun ray). It is hidden behind closer geometry. `office2` now has cool moonlight shafts (`beams=0` removes them). `ceiling_lamp` and `desk_lamp` have cones.
- **Atmosphere:**
  - Depth and height haze behind the subject.
  - Bloom on emissives, and bokeh discs on out-of-focus lights.
  - Light shafts from the sun or from bright windows.
  - Clouds in day and dusk skies, stars at night.
- **Grade:** soft filmic shoulder, split toning (cool shadows, warm highlights), S-curve contrast, near-black navy blacks, vignette and a very light grain.
- **Cost: none.** AO, DOF and bloom now run at half or quarter resolution, which pays for the new passes. Measured on 16 frames of ep1 + ep5 at RSCALE 1.0 with 2 parallel workers, the time per frame went from 4.21 to 4.14 s (ep1) and from 2.50 to 2.37 s (ep5), i.e. −2 to −5 %. `LIGHT3=0` in the environment brings back the old renderer. It is an emergency switch, and it was also used to make the before/after.

**Rules for new sets (every episode)**
1. Light every set with 2–4 **visible practical sources** in frame: pendant or desk lamp, neon sign, window, screen, fire, street lamp. Use `pendant()`, `ceiling_lamp()`, `desk_lamp()`, or emissive props plus `add_light`. Interiors need at least one `add_beam` (lamp cone or window shaft).
2. **Layer the depth:** foreground prop (desk edge, plant, crate) → characters → mid-ground set dressing → background (window onto a city or mountains, street, sky). Never put a flat wall right behind the faces: use shelves, posters, windows or a doorway. Keep big walls in muted, darker colours, not saturated orange or yellow.
3. **Warm vs cool:** warm practicals inside, cool light outside (window, night street, screens). Day exteriors: warm sun, a blue sky with clouds, coloured awnings and signs, and cables or flags across the street for detail.
4. Background pieces stay `nc()` (no shadow casting) so renders stay fast. Small props near the characters can cast shadows.
5. Check a few frames with `RSCALE=.5 python3 peek.py ...`. If a set looks too dark or too bright, change `S.look` rather than the materials.

**Ready-made v3 sets** are in `sets_v3.py`. They are optional, built for the Red Bull story but reusable:
- `thai_street`: a Bangkok shophouse street by day, with signs, awnings, cables, flags, a food cart and a tuk-tuk.
- `tonic_lab`: a 1970s tonic pharmacy/workshop, with bottle shelves, a workbench, a steaming kettle, fans, pendant cones and a window shaft.
- `alpine`: an Austrian meadow with snowy peaks, a pine forest and a chalet.
- `office80`: a 1980s marketing office with an Alps window, a rotary phone, a typewriter and posters.

How to use them:
- Envs: `TROPIC`, `ALPINE`, `WARM_INT`.
- Build a scene with `scene_v3(cam, env)`. Cameras are in `CAMS3[set]` and grounds in `GROUNDS[set]`.
- Preview: `sets_v3.demo('thai_street', 'wide')`.
- Props: `amber_bottle`, `crate`, `kettle`, `fan`, `pendant`, `pine`, `peak`, `tuktuk`, `food_cart`, `power_pole`, `rotary_phone`, `typewriter`.

**Template fixes (30/11)**
- `eps/c2_ep01_youtube/person.py` had been overwritten by the compte 1 version (v1 + coats, no `hand_params`), so a fresh `c2_new_ep.sh` work dir crashed on any v2 pose. It is now the v2 person.py from ep5, with all casts up to Nutella. Compte 1 keeps its own person.py with coats in `eps/ep13_c2/`.
- `c2_new_ep.sh` no longer turns `c2e1` paths into `c2e1N` for episodes 10–19.
- The template `run_c2.sh` now renders at RSCALE 1.0.

## 15. v4 (Arthur 30/11 night) — more detail, characters touching each other, real windows, louder announcer
Arthur: "encore plus de détails, plus de nouveaux décors très travaillés, de vraies fenêtres où on voit à travers; les personnages se serrent la main, se saluent, se font un câlin, l'un monte sur l'autre en rigolant; tristes = à genoux; réussite/vente = ils sautent de joie tous ensemble, se serrent les bras, des billets qui explosent derrière eux; dessine plus d'objets (le cuisinier ne doit pas remuer dans le vide); meilleures ombres, plus de couleurs et de vivacité; l'annonceur encore plus fort, qui casse les codes."
See `style_c2/v4_interactions.png`, `style_c2/v4_sets_google.png`, `style_c2/v4_light_before_after.png` (top v3, bottom v4).
All files are in the template `eps/c2_ep01_youtube/` (so `c2_new_ep.sh` copies them): `interact.py`, `sets_v4.py`, `light3.py` (v4), `c2_audio.py`, `person.py` (hats), `chip_sets.py`.

**RULES FOR EVERY EPISODE FROM EP8**
1. **Characters interact** (`import interact as I`). Every episode uses AT LEAST 4 different two-person/group moves, on the story beats:
   meeting/deal = `I.handshake(a, b, c, t)`; reunion/love = `I.hug`; small win = `I.high_five(a, b, c, t, t0)` (+ `I.high_five_flash` at contact);
   joking/teasing = `I.piggyback(carrier, rider, c, t)` (rider laughing); team spirit = `I.shoulders([...], c, t)`;
   BIG success / sale / money = `I.group_jump([...], c, t, t0)` + `I.money_burst(S, c_behind, t, t0)` (bills exploding behind them) or `I.confetti`, then `I.money_rain` while the panel shows the number;
   sadness / failure = `I.kneel_sad(t)` (on both knees, hands on face, sobbing) or `I.kneel_beg(t)`; shock = `padd(SHOCK, I.fall_back(t, t0))`.
   Each move returns `[(nm, pos, yaw, P), ...]`: draw them with `guy(S, nm, pos, yaw, P=P, expr=...)` (expr laugh/love/sad per beat).
2. **Hands always touch real objects.** Never mime in the void: if someone stirs, there is a pot/ladle IN the hand and the hand is IN the pot.
   Use `I.prop_in_hand(S, h, 'r', 'ladle'|'spoon'|'phone'|'cup'|'paper'|'money'|'box'|'pan'|'book'|'bag'|'laptop'|'sign')` with the h returned by guy(),
   and `P = I.reach(nm, pos, yaw, P, 'r', target_point)` (IK, cached) to put a hand exactly on a target (pot, keyboard, door handle, shoulder, a cheque).
   Every prop named in the narration is visible in the shot that mentions it.
3. **New, detailed sets each episode** (2–4 sets written for the story, plus inserts): build them like `sets_v4.py`:
   back wall with REAL see-through windows `window_wall(S, z, [(cx, cy, w, h), ...], ...)` + an outside 3D world behind it (`outside_campus`, `outside_suburb`, `SX.city_outside` at night, or your own),
   dressing everywhere (`dress_shelf`, `desk_clutter`, `cable_run`, plants, posters, clocks, boxes), 2–4 practical lights + beams, a rug/floor pattern (`rug_ground`).
   Interiors: `scene_int(cam, lt)` (env INT_DAY + look LOOK_INT); exteriors: `scene_out`.
   Ready for Google (ep8): `dorm96` (Stanford dorm + LEGO disk case), `garage98` (Menlo Park garage, open door onto the street, washer/dryer, ping-pong), `porch98` (professor's porch, the $100k cheque), `gplex` (colourful 2000s office, lava lamps, bean bags, slide). Cameras in `CAMS4`, preview `sets_v4.demo('dorm96', 'main')`.
4. **Light v4** is automatic (`light3.V4`: +26 % saturation, +30 % contrast, deeper ambient shadows, stronger AO contact shadows, stronger rim). `LIGHT4=0` = v3 look.
5. **Announcer louder / hype**: run `python3 c2_audio.py "HOW WAS X CREATED"` instead of the manual step 4: it does prep_voice + align5 + title trim + TITLE FX (hard compression, presence + bass boost, drive, short stadium echo, loudnorm -13 LUFS vs narration -19) + concat + timing shift + title_words.json (check the onsets on a peek; fix by hand if a word slams early/late). Prompt for the announcer: `[shouting][very excited][hyped] HOW WAS X CREATED?!` (eleven_v4, voice dHd5gvgSOzSfduK4CvEg, 1 take).
6. Budget: interactions cost ~0 (IK cached); v4 sets ~+10–20 % render time. Keep RSCALE 1.0; if a run is late, drop to RSCALE .85 rather than skipping the slot.

7. **OURS QC (01/12):** every episode passes the OURS inspector (OURS.md, pipeline/qc_ours.py: automatic geometry check + frame sheets) before and after the render. Sets: roofs are closed gables (`sets_v4.gable_roof`), never two loose slabs.
- HQ (ep14): hq.py = PCF25+SSAO multi-échelle+contours+unsharp, RSCALE=1.0 (~90 min de rendu).
8. **Fluidity v4.1 (Arthur 01/12):** (a) `finish_c2.sh` makes the final video 60 fps with motion-compensated interpolation (scene-cut aware, ~6 min; `FPS60=0` only if the slot is at risk). (b) Walks: `p, yaw, P = I.walk(lt, t0, t1, a, b, yaw_end)` — legs follow the distance travelled (no foot sliding), speed eases in/out, body turns along the path then to yaw_end. Never use walk_in + walkp(lt) again. (c) Faces: `expr=I.expr_blend(lt, [(0, 'think'), (t_word, 'shock')])` instead of switching expr strings (no face pops). (d) After each cut add `padd(P, I.settle(st, 0))` so the first frames are never frozen. (e) Camera: every sub-shot keeps moving (cam() keys), and the cut lands ON the word (Wd(...) - .1).
   Files must stay < 100 MB (GitHub limit for kx7-media): normal 60 fps capped at 6 Mbps, HQ at 7 Mbps. Check `ls -la` before pushing.
9. **Sets & light v4.2 (Arthur 01/12 "encore plus, surtout décors et lumière"):** `window_wall` now adds a baseboard, crown moulding, picture rail, outlets, a sun shaft + a light per window and floating dust motes (pass `motes_t=t`). New dressing: `string_lights(S, a, b, n, sag, t)` (colourful fairy lights that light the wall), `cork_board`, `floor_clutter` (book stacks, boxes, backpacks, bins, sneakers near the walls), `dust_motes`. Interiors' look 'warm' is now two-tone: warm key + teal rim, stronger bloom and light rays. Rule: every interior has fairy lights OR practical lamps in frame, a window with a shaft, and clutter on the floor + walls (no empty floor area larger than 2 x 2 around the characters). See `style_c2/v42_sets_light.png`.
