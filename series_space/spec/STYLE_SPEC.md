# STYLE SPEC: "red kinetic doc" series (cosmo-style), rebuilt at 1080x1920 / 30 fps

Source: ref.mp4, 1024x576, 30 fps, 83.7 s. Content runs 0–79.73 s; 79.73–83.7 is the TikTok platform outro (do not reproduce). There is also a TikTok watermark in the corner (platform overlay, do not reproduce).
Measured values are in ref pixels (576 high). "→V" gives the 1080x1920 value.

## 1. Scene list (42 content scenes; cuts = frame diff >27, checked visually)
| # | t (s) | dur | big word | subtitle | bg | image element |
|---|---|---|---|---|---|---|
|1|0.00|1.80|CŒUR HUMAIN (dark on red)|small dark|red|ECG line bottom-left, ends in a dot|
|2|1.80|2.57|26 MILLIARDS (white)|white|space|red planet, right half|
|3|4.37|2.77|INACCESSIBLE (white)|white|hyperspace streaks|—|
|4|7.13|1.93|VOYAGER 1|white|space|probe cut-out, left|
|5|9.07|3.27|LE PLUS LOIN|white|space|tiny probe, right|
|6|12.33|0.93|18.11.2026 (dark)|dark|red|— (metallic letter glint)|
|7|13.27|2.03|— (info card)|—|red photo|probe photo + small white card with 3-line text|
|8|15.30|4.27|21 H → 24 H (counter)|dark|red|planet left + light-beam line travelling right|
|9|19.57|1.03|À SON BORD|"Voyager 1"|red, record texture|golden-record engraving|
|10|20.60|1.37|DISQUE EN OR|dark|red|big black disc, left|
|11|21.97|2.47|EXTRATERRESTRES|white|space|small red planet below|
|12|24.43|1.70|1977 (white, metallic)|white|red photo|portrait behind the number|
|13|26.13|5.50|CARL SAGAN (dark)|dark|red|portrait left → turns to silhouette|
|14|31.63|1.30|UN BÉBÉ (red on black)|red|black|red audio bar-graph bottom|
|15|32.93|1.27|THE BEATLES|dark|red|group photo right|
|16|34.20|0.87|REFUSÉ (white, big)|white|red photo|full-frame photo|
|17|35.07|1.67|CHUCK BERRY|dark|red|silhouette left|
|18|36.73|1.77|LA PISTE|dark|red|dark disc in front of the word|
|19|38.50|1.50|PAS DE MUSIQUE (red on black)|—|black|thin red progress line + dot|
|20|40.00|1.97|ANN DRUYAN|dark|red|portrait left → silhouette|
|21|41.97|1.67|CERVEAU|dark|red|2 wavy sine lines bottom|
|22|43.63|1.13|+ CŒUR|dark|red|ECG line|
|23|44.77|1.30|1 HEURE (white)|white|red photo|silhouette|
|24|46.07|1.03|2 JOURS AVANT|dark|red|portrait right|
|25|47.10|1.80|FIANCÉS|dark|red|2 portraits, left + right|
|26|48.90|2.47|ENREGISTREMENT|dark|red|wavy lines (EEG)|
|27|51.37|2.23|AMOUREUSE|dark|red|portrait right|
|28|53.60|2.70|GRAVÉ (white, metallic)|white|red|record close-up|
|29|56.30|1.57|DANS L'ESPACE|white|space|probe right|
|30|57.87|2.67|1996 (white)|white|red photo|silhouette|
|31|60.53|1.73|HISTOIRE D'AMOUR|dark|red|2 portraits|
|32|62.27|2.67|47 421 → 61 000 KM/H (counter)|white|hyperspace|—|
|33|64.93|0.80|BIENTÔT (glitch in)|dark|red|battery bar 28%→12% + "%" counter|
|34|65.73|1.43|SILENCE (white)|white|space|tiny probe below|
|35|67.17|2.30|LE DISQUE|dark|red|dark disc in front|
|36|69.47|1.37|1 MILLIARD|white|space|small planet|
|37|70.83|1.80|UN JOUR|white|space|small circle-icon + "LA TERRE" label|
|38|72.63|2.40|DERNIÈRE TRACE (RGB glitch)|white|space|big planet arc rising from bottom|
|39|75.03|1.40|UN CŒUR AMOUREUX|white|dark photo|silhouette|
|40|76.43|1.70|ABONNE-TOI (CTA)|@handle|red|ECG line|
|41|78.13|1.60|CHANNEL NAME|—|red|dark disc in front|

Scene duration: median 1.73 s, mean 1.95 s, range 0.8–5.5 s (count 42 in 79.7 s → ~32 cuts/min).
Background mix: red ≈ 60%, dark space ≈ 30%, pure black ≈ 5%, hyperspace ≈ 5%.

## 2. Typography
- BIG WORD: Anton Regular, `/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf` (side-by-side check: fontcmp.png, near-exact; width/cap ratio of "SILENCE" = 3.33 ref vs 3.35 Anton → tracking 0). Anton cap height = 0.86 × font size. ALL CAPS, one line, max 2–3 words.
  - Size: fit to width. Short word alone: width 68–78% of frame (SILENCE cap 210 px = 36% of H). Word sharing the frame with an image: width 44–50%, cap 76 px (13% of H).
  - →V: alone: width = 84% of 1080 (≈ 900 px), cap height capped at 340 px (font ≤ 400 px). With an image: width ≈ 80%, cap 200–260 px. Never 2 lines unless the phrase is longer than ~14 characters; then 2 lines with line spacing 1.0× cap + 0.12× cap.
- SUBTITLE: DejaVu Sans Bold, `/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf`, sentence case, 1 line, constant size whatever the big word (ref cap 14–16 px = 2.6% of H). Centred on the big word's centre x. Gap (word baseline → subtitle cap top) = 31 px ≈ 0.4× cap of a 76 px word; →V: subtitle font 40 px (cap ≈ 29 px), gap 40 px.
- COLOURS (sampled):
  - text white `#F8EAEC` (slightly pink white; use `#F8ECED`)
  - dark text on red `#160108` (darkest `#130001`)
  - subtitle on red `#150106`; subtitle on dark = white `#F0F0F0`
  - red text on black (UN BÉBÉ, PAS DE MUSIQUE) `#E0102E`
  - Rule: red bg → dark text; space / photo / black bg → white text (red on black for 2 "negative" beats).
- PER-LETTER EFFECTS
  - Metallic glint (signature, on ~every big word): one random letter is painted with a vertical-stripe gradient (horizontal profile: `#2A2A2A` edge → `#FFFFFF` centre stripe → `#3A3A3A` edge, like a chrome cylinder) for 2–4 frames, then back to normal. 1 glint every 0.3–0.6 s, a different letter each time. Seen in 18.11.2026, 1977, ANN DRUYAN, BIENTÔT, CERVEAU, BALEINES, DERNIÈRE TRACE, ABONNE-TOI.
  - Static metallic word (GRAVÉ, 1977, 1996, UN JOUR): a whole white word with a vertical gradient top `#FFFFFF` → bottom `#C8B8BC` plus the glint.
  - Entry glitch (BIENTÔT, frames 0–3): 3–5 horizontal slices shifted ±20–40 px (→V ±40–70), a red/blue duplicate offset ±6 px, a 6 px strike line across the word at 55% height, then a clean cut to the normal word.
  - RGB split (DERNIÈRE TRACE, mid-scene, 2 frames): R channel −8 px, B +8 px (→V ±14), white ghost +4 px, slice offsets on the whole frame (planet too).
  - Occlusion: the word sits BEHIND a dark disc / planet / portrait (LA PISTE, LE DISQUE, channel name, À SON BORD): draw the word, then the object over it.

## 3. Animation (30 fps, measured on 6 cuts: 12.33, 20.6, 24.43, 40.0, 57.87, 75.03, plus 62.27)
- CUT: always a hard cut + WHITE FLASH. Mean luma after the cut (steady ≈ 57): f0 = 145–150, f1 = 93–101, f2 = 72–80, f3 = 60–64, f4 = steady. → white overlay alpha 0.45, 0.20, 0.09, 0.03, 0 (≈ ×0.42 per frame). No crossfades anywhere.
- WORD ENTRY (same frames): scale 1.14 → 1.085 → 1.05 → 1.03 → 1.01 → 1.00 over f0–f5 (ease-out, roughly 1 + 0.14·0.6^n). Gaussian blur σ ≈ 4 px at f0 and 2 px at f1, then 0 (→V σ 8 / 4). Opacity is already 1 at f0. The whole frame (bg + image) takes the same punch-in and blur, so it reads as a camera "impact zoom".
- IDLE: the word mostly holds still (SILENCE / UN JOUR width constant ±0.5%). Some beats creep in: 18.11.2026 width +3.5% in 0.6 s. Rule: idle zoom 0–1.5%/s on the bg/photo layer, 0–1%/s on the text; stars twinkle.
- COUNTERS: numbers count up with ease-out (KM/H 5 379 → 60 891 in 15 frames, then slow to the final value); battery % counts down 28 → 12 in ~22 frames, the bar shrinking with it. Spaces as thousands separator.
- PHOTO EXIT: a portrait darkens to a silhouette over the last ~6–8 frames (brightness ×1 → ×0.25), soft left edge.
- EXIT: none, the next cut does it.
- SFX: every cut has a whoosh/impact (HF energy +8.5 dB in the 0.2 s after a cut vs before). Integrated loudness −17.3 LUFS. →V target −14 LUFS for TikTok.

## 4. Image treatment
- DUOTONE / gradient map for every photo (luma percentiles sampled): p3 `#1A0104`, p25 `#36010B`–`#7F0219`, p50 `#590212`–`#C10122`, p75 `#C4022C`, p97 `#F899A9` (portraits up to `#F8ECED`).
  → LUT stops: 0.00 `#120003`, 0.35 `#5A0213`, 0.60 `#C4022C`, 0.85 `#F07A90`, 1.00 `#FCE4E8`. Contrast +20% before mapping. Cut-out subjects (bg removed) with an 18–30 px feathered edge (→V 35–55 px).
- RED BACKGROUND: radial gradient, centre `#D60024` → edges `#B2012E` (top-left, magenta) / `#C3001C` (bottom-right), ≈ −15% luma at the corners. Very low grain (σ 0.3), so it reads as smooth.
- SPACE BACKGROUND: base `#12010A`, maroon nebula clouds `#3B0314` (top corners, soft, low-frequency), stars: 30–60 tiny dots plus 4–6 four-point sparkles (white `#FFFFFF`, 8–14 px →V 14–24), grain σ 1.6.
- BLACK BG: `#0A0004`.
- Planet: red sphere with pink highlights (`#F37E94` → `#130206`), outer glow red `#FF2050` at 40%, radius 25–40% of H; or an arc rising from the bottom edge.
- Recurring graphics (stroke widths →V):
  - ECG heartbeat line: dark 4 px stroke (on red), flat → 1 spike up ×3 the base height → dip → flat, ending in a white dot (r = 8 px), left third, near the bottom.
  - Hyperspace: 300–500 radial white streaks from the centre, length 40–300 px, alpha 0.4–1, moving outward.
  - Sine/EEG lines: 2–3 dark thin (3 px) wavy lines across the full width, below the subtitle, phase scrolling.
  - Audio bars: vertical red bars, random heights, along the bottom.
  - Concentric circles (radio target): dark 3 px rings + a filled centre dot.
  - Battery: dark outline 6 px, rounded, fill dark, % label in Anton under it.
  - Info card: white `#F2F2F2` rect, radius 4, small grey date line + 3 lines of bold dark text, shadow.
  - Dark disc: `#140003` filled circle, diameter ≈ 70% of H, soft edge, occludes the word.
  - Progress line: thin red 3 px horizontal line + dot (PAS DE MUSIQUE).
  - Light beam: thin white line with a glow travelling from the planet to the right edge.
- GLOBAL: no letterbox, no frame/borders, no emoji, no kinetic captions of the voiceover (the subtitle is a caption *line*, not a transcript).

## 5. Layout for 1080x1920
- Safe zone: all text between y = 290 and y = 1440 (15%–75%), x margin 70 px (right 140 px for the TikTok buttons).
- Default: big word block centred, optical centre at y ≈ 760 (40% of H); subtitle under it.
- Word + image: the image sits ABOVE the word (portrait / probe / planet, y 300–720) or BELOW it (planet arc, graphs, ECG, battery, y 1000–1400). Landscape "image left / word right" becomes "image top / word bottom-centre". Two portraits → left and right at the top, word in the middle.
- Occlusion beats: disc/planet centred at y ≈ 800, diameter 760 px; word at the same y, behind it.
- Full-photo beats (REFUSÉ, 1977, 1996): photo fills the frame (cover-crop), word at 60% of H, white, overlapping the subject's chest.
- Bottom 25% stays graphic-only (ECG, waves, planet arc), never text.

## 6. Signature traits (in order of importance)
1. Monochrome red/black: every pixel is on the red LUT; the only off-palette colours are white text and RGB glitch fringes.
2. One huge condensed Anton word per beat + a tiny bold DejaVu subtitle (huge-small contrast ≈ 10:1).
3. A cut every ~1.7 s, always a hard cut with a white flash (0.45 → 0 in 4 frames) and an impact zoom (1.14 → 1.0 in 5 frames) + whoosh.
4. Metallic glint on one random letter, recurring through the scene.
5. Alternation: red bg with dark text ↔ dark starry space with white text.
6. Duotone cut-out portraits that darken into silhouettes.
7. Words hidden behind discs/planets (occlusion), plus the dark ECG / sine-line motifs.
8. Number counters (speed, %, dates) as the "data" beats; glitch/RGB split reserved for 1–2 dramatic words.
9. Ends: ECG + "ABONNE-TOI" (→ "FOLLOW") + @handle, then the channel name behind a disc.

## Reference files (this dir)
fontcmp.png (font match), tr_*.jpg (frame-by-frame cuts), scenes_a.jpg / scenes_b.jpg (scene grid), s_bientot.jpg (glitch + battery + glint), s_derniere.jpg (RGB split), f_*.png (full-res stills), diff.npy (per-frame diff).
