# Compte 2 — Episode 1 "How was YouTube created?" — brief (Arthur, 28/11 evening)

STATUS: script written (script.txt), NOT produced yet. Blocker: downloads from elevenlabsusercontent.com were refused by the network (Arthur is adding it in claude.ai Settings > Capabilities).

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
