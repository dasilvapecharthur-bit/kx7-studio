# Compte 2 — Episode 1 "How was YouTube created?" — brief (Arthur, 28/11 evening)

STATUS (28/11 night): PRODUCED by compte 2. Network to elevenlabsusercontent.com works now. Sent to Arthur for review, NOT published.

## Arthur's choices (do not ask again)
- Length ~1:30.
- Style = EXACTLY like his reference video (reference_style_sheet.png): LOW-POLY 3D, blocky faceted characters, night city through a big window, dark navy/blue mood, holographic UI panels with cyan neon border floating above characters, chips/badges, captions at the TOP in white bold.
- REAL animation with the 3D engine (like eps/ep12_3d) — characters walk, gesture, talk with mouth sync, react. NOT images that just move. AI images only as painted backgrounds (plate9).
- Fluid film-like motion: use pipeline/motionlib.py (perform() springs/follow-through, antic_action anticipation->overshoot->settle, ease curves, breathe/weight_shift idle, jump with squash, camera moving 80-95% of the time).
- All backgrounds/images in VERTICAL 9:16 (first test came out 1280x720 — wrong; set aspect explicitly).
- Opening of EVERY video: big title read ALOUD by a hype announcer, loud & energetic, with whoosh + bass hit + zoom, ultra dynamic first second.
  - Announcer voice: "Ed – Late Night Announcer" dHd5gvgSOzSfduK4CvEg (chosen by Arthur; same on every episode).
- Narration voice: the "little guy" voice from compte 1: fBD19tfE58bkETeiwUoC, eleven_v4, 1 take.
- Fun story background music (new, not compte 1's), word-by-word captions as usual (subs.py), English only, jokes but TRUE facts.
- Show Arthur a few images first before producing (done once in landscape; redo vertical).

## Style test already made (ElevenLabs flow uyHBmhnL78IhyeCOiTe6, gpt-image-2, landscape, Arthur liked the look)
- zoo + "ME AT THE ZOO" panel; founders above pizzeria + "TUNE IN, HOOK UP" / "0 USERS"; shocked founder + "$1,650,000,000 SOLD OCT 2006".

## Facts checked
- Founders Chad Hurley, Steve Chen, Jawed Karim, ex-PayPal. Domain youtube.com 14 Feb 2005. Started as dating site "Tune In, Hook Up"; offered women on Craigslist $20 to post dating videos, no takers. First office above a pizzeria in San Mateo. "Me at the zoo" 23 Apr 2005, 19 s, San Diego Zoo, "really, really, really long trunks". Google bought it 9 Oct 2006 for $1.65B in stock; never made a profit. >1M views/day by Sept 2005 (Entrepreneur 2006).

## How it was made (compte 2 method — reuse for every episode)
- Work dir /home/claude/c2e1 (copy of eps/ep11_full + the files of this folder). Sources here: c2lib.py (blocky low-poly chars `blocky()`, CAST2, poses, office/night city set, `holo()` panels with cyan beam, `chips()`, `bubble()`), cshots.py (one function per shot s00..s17), gsfx_c2.py, finish_c2.sh, subs_c2.py (SUBS_FS size, captions at TOP SUBS_Y .072).
- City backdrop = procedural (mkcity.py -> plates/city.png), zoo/elephant/pizzeria = 3D boxes. No AI images used.
- Voices: title = Ed dHd5gvgSOzSfduK4CvEg (1 take, title.wav, trimmed, +0.17 s), narration = fBD19tfE58bkETeiwUoC eleven_v4 1 take -> prep_voice.py 1.08 -> align5.py -> timing shifted by title length (key 'title', shot s00 = title card).
- Music: assets/c2_music.mp3 (ElevenLabs music v2.5, chiptune-pop 112 BPM, ~95 s) = compte 2 series music.
- Render: RSCALE=.75, 2 x grender.py, ~70 min for 90 s. Check frames with peek.py (true colours; sheet.py swaps R/B).
- Credits ep1: voice 1295 + title 45 + music 900 = 2240.
