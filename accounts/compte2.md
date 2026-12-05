# Compte 2 — "Origin Story" (provisional name)

- Claude account: Arthur's second Claude account.
- Series: **different from compte 1** (never repost compte 1 videos, no Otto).
  - Working name: **Origin Story** (Arthur liked it 28/11; availability on YouTube/TikTok NOT checked, he fears it is taken; alternatives: "Who Made It?", "How It Began"). Arthur confirms the final name.
  - Concept: funny educational "how was X created?" videos. X = any object or person with a real, quirky history (a screwdriver, Leonardo da Vinci...). Real people drawn as look-alike characters.
  - Facts stay TRUE (history cannot be changed), told in a funny way.
  - A new set of characters each episode, but ONE fixed visual style = the channel's signature.
  - Format: opening question title ("How was ...?"), English narration (ElevenLabs), own background music (not the same as compte 1; to pick together), >= 90 s unless Arthur says otherwise.
  - Audience: kids (visuals/humor) + adults (general culture).
  - Style: **2D animation of good quality** (NOT static images, NOT a Ken Burns slideshow). Retro video-game / pixel look, cleanly made. Arthur was also open to 3D pixel; he wants quality above all.
  - 28/11 UPDATE: Arthur finally chose LOW-POLY 3D like his reference (eps/c2_ep01_youtube/reference_style_sheet.png), made with the 3D engine + c2lib.py. Method: eps/c2_ep01_youtube/BRIEF.md.
  - (old) NOTE: START.md says "3D engine only". For compte 2 Arthur asked for 2D/pixel instead. His request wins for this account; check that the engine can do it, and do a short style test that Arthur validates BEFORE episode 1.
  - Ideas Arthur mentioned for later (not now): silent sketch videos (Roblox-style character or baby) that work in every language.
- TikTok: `clip2r6x` — Windsor account id `_000b08-ZpoxrryJFnL5PHFpQRuJfxt-G_GY`. **To confirm with Arthur** that this is the right account (Arthur says it is an old account with ~900 followers; its login e-mail is arpechsnkrs8@gmail.com).
- YouTube: `abraca_edit` (@abraca_edit-l7x) — vidIQ id `UCqqJkP5K4augomO4VEZRyKQ`. Arthur plans to rename the channel.
- vidIQ account for this Claude account: arpech50@gmail.com (free plan, 1 TikTok max). It still lists compte 1's TikTok `verybounce` (`_000YD6irhYJ53XIGSxg4ir7IjZTYnsgc16d`): **NEVER publish on it from compte 2**. Do not touch compte 1 channels.
- Publishing:
  - YouTube → vidIQ (`vidiq_video_upload`, `draft_create`, `publish`), platformAccountId above.
  - TikTok → Windsor `create_video_post` on `clip2r6x` (vidIQ TikTok is taken by verybounce). Not tested yet: test with episode 1 and note the result here.
  - Windsor stays on dasilvapecharthur@gmail.com (trial plan); it does not know the YouTube channel yet (not needed).
- Publish: every day at **19:00 Paris only** (Arthur 01/12; was 14:00 + 01:00).
- Media file name in kx7-media: `c2_vAAAAMMJJ.mp4`
- Daily reminder: send_later **17:30 Paris** (not created yet).
- ElevenLabs: its own account (separate credits from compte 1), Creator plan reported active, ~131,000 credits/month, free for 3 months (student offer). Arthur allows using it for images at the start. Still 1 voice take per episode, budget in GUIDE. Keep vidIQ spending at zero credits: free actions only, no paid vidIQ plan (Arthur's wish).
- Voice/Otto reference image: not reused (new series).

**SCHEDULE CHANGE (Arthur 01/12 20:50, low on credits): ONE video per day, posted at 19:00 Paris ONLY (TikTok + YouTube). No more 14:00 and no more 01:00 posts. The daily task starts at 15:32. Netflix (ep9) posted 01/12 evening.**
**Netflix (ep9) was published on 01/12 ~21:40 (Arthur: "pose-la maintenant"): YouTube d9I9BV6zqbY made public, TikTok posted now. The 02/12 15:32 run makes the NEXT unchecked topic normally, posted at 19:00.**
## v5 "PERCER" (Arthur 05/12) — READ GROWTH_C2.md FIRST: IT WINS OVER EVERYTHING BELOW
Arthur 05/12: "je veux que la prochaine vidéo perce, tu as tous les droits, change la vidéo si tu veux". From ep13 every episode follows GROWTH_C2.md: hook title (never "How was X created?"), NO announcer/title card, hook image + top-third hook text on frame 0, 55–60 s (~170–190 words, tempo ~1.15–1.2), one story with a twist (max 3 dates), captions SUBS_Y .64 size 78, loop ending (no spoken comment CTA), new TikTok caption / YouTube title formats, topic queue v5 (GROWTH_C2.md) replaces the old queue order. The steps below still apply for setup, sets, v4 animation quality, OURS, render, publishing, logging — except where GROWTH_C2.md says otherwise.
- If accounts/compte2.md already logs an episode SCHEDULED for today's 19:00 slot (vidIQ post ids present), do NOT produce another one: check its vidIQ status, and stop.

## DAILY PRODUCTION (compte 2) — follow exactly
**v4 (Arthur 30/11 night) — MANDATORY from ep8: read STYLE_C2.md §15 first.** Characters interact (handshake, hug, high-five, piggyback, arms over shoulders, group jump + exploding money, kneeling when sad), hands always hold/touch real props (interact.prop_in_hand / interact.reach), 2–4 NEW detailed sets per episode with real see-through windows (sets_v4.window_wall + outside_*), light v4 (automatic), louder hype announcer via `python3 c2_audio.py "HOW WAS X CREATED"` (replaces the manual title/timing work of step 4). Google sets are ready in sets_v4.py (dorm96, garage98, porch98, gplex).
**OURS (Arthur 01/12) — MANDATORY:** after writing the shots and BEFORE `run_c2.sh`, launch the agent OURS (Agent tool, general-purpose, prompt in OURS.md) and apply every CRITICAL/MAJOR fix it gives, re-run OURS until PASS (max 3 rounds; keep the 01:00 / 14:00 slot safe). After the render, run OURS in POST-RENDER mode on the MP4, delete the segments it lists and re-run run_c2.sh (resumes) if there is time before the slot. Log OURS's verdicts in the episode line. Plan time: start the render at the latest 95 min before the slot.
Arthur 29/11: TWO NEW VIDEOS EVERY DAY: one posted at **14:00 Paris** (task starts 10:32) and one at **01:00 Paris** (task starts 20:33), on TikTok + YouTube, fully automatic (he does not review before posting). Reply to him in very short French.
Template = eps/c2_ep01_youtube (BRIEF.md explains every file). Style = low-poly faceted people (person.py), sets_c2.py, holo panels, word-by-word captions bottom (SUBS_Y .80, size 64, keywords yellow), Arthur's music assets/c2_music.mp3, title read by Ed with words slamming in one by one + BOOM.
1. Setup: add_repo kx7-studio (push) + clone + `bash restore.sh`; add_repo kx7-media (push) + clone to /home/claude/kx7-media. `bash pipeline/c2_new_ep.sh NN` (NN = next episode number) -> /home/claude/c2eNN.
2. Topic: take the first unchecked line of the TOPIC QUEUE below and CLAIM IT IMMEDIATELY (check the box + add the date/slot, commit + push kx7-studio before anything else, so the other daily slot never takes the same topic); research true facts (WebSearch, 2-4 searches).
3. Script: script.py TXT with [s01]..[s17] markers, ~220 words, English, funny, TRUE facts, structure like ep1 (hook -> people -> struggle -> twist/big moment -> ending + "What should we explain next? Tell me in the comments.").
4. Voices (ElevenLabs, account_get_usage first, 1 take each, generations_count 1): title "[excited][shouting] HOW WAS X CREATED?!" voice dHd5gvgSOzSfduK4CvEg eleven_v4 -> title_raw.mp3 -> trim to title.wav (see BRIEF); narration voice fBD19tfE58bkETeiwUoC eleven_v4 -> raw.mp3; `python3 prep_voice.py 1.08`, `python3 align5.py`, then shift timing by the title length + 0.17 s exactly like ep1 (BRIEF.md) and measure TITLE_T word onsets of title.wav -> title_words.json + TITLE_T in cshots.py. Download ElevenLabs files with curl from the signed URL (works).
5. Shots: Arthur 29/11 wants VERY EXPRESSIVE characters: in every sub-shot use the v2 options (STYLE_C2.md §13: expr=..., handL/handR, shrug, twist, lean, squash/jump, gesta/follow/bounce) — no stiff standing. Rewrite cshots.py shot functions for the new story (reuse c2lib/person/sets_c2 helpers; new characters per episode = new CAST entries in person.py; ~50 sub-shots, camera always moving, panels/chips on keywords). Check with `RSCALE=.5 python3 peek.py t1 t2 ...` (true colours) — 1-2 peeks per shot max. Fix framing.
   - SETS & LIGHT v3 (Arthur 30/11 "beaucoup plus beau"): follow STYLE_C2.md §14. Every set needs 2–4 visible practical lights (`pendant`/`desk_lamp`/neon/window + `add_light`), at least one `add_beam` indoors, layered depth (foreground prop → people → dressing → window/background), and muted dark walls, never a flat bright wall behind faces. The v3 renderer (light3.py) is automatic; reuse `sets_v3.py` when it fits (thai_street, tonic_lab, alpine, office80 were made for Red Bull). If a frame looks wrong, tune `S.look`. `LIGHT3=0` is only an emergency fallback.
6. Render: `nohup ./run_c2.sh &` (renders, gsfx_c2.py, finish_c2.sh -> /mnt/user-data/outputs/<name>.mp4; set OUT name + SUBS_KEYS in finish_c2.sh). ~75 min on 2 CPUs. KEEP THE SESSION ALIVE with foreground `sleep 590` loops until finish.log has ALLDONE (background jobs die when the turn ends). If segments are missing, re-run run_c2.sh (it resumes).
7. Publish (Arthur 29/11: YouTube gets the 1440p HQ file, made by finish_c2.sh as <OUT>_hq.mp4, ~3 min extra; if your finish_c2.sh lacks the HQ step, copy it from eps/c2_ep01_youtube/finish_c2.sh): copy the normal MP4 to /home/claude/kx7-media/c2_vYYYYMMDD.mp4 AND the HQ one to c2_vYYYYMMDD_hq.mp4, commit, `git -c push.negotiate=true push`; vidiq_video_upload the normal file for TikTok and the _hq file for YouTube (two uploads, two drafts or per-destination media); vidiq_social_post_draft_create with publishAt = the slot time (YYYY-MM-DDT14:00:00+01:00 for the midday slot, next day T01:00:00+01:00 for the night slot):
   - TikTok `_0009bvvMqisI9C5xulZpq2V_OYf09TfVpX3` ("origin story" = clip2r6x): PUBLIC_TO_EVERYONE, allowComment true, isAiGenerated false, musicUsageConfirmed true. Caption = EXACTLY "How was X created? <emoji> #originstory #x #history #funfacts" (Arthur 29/11: simple, no story sentence).
   - YouTube `UCqqJkP5K4augomO4VEZRyKQ` (abraca_edit): public, title "How Was X Created? <emoji> #shorts", description "How was X created? <emoji>" + newline + "#shorts #originstory #x #history #funfacts".
   Arthur 29/11: "ne me demande pas la permission pour programmer, fais-le seul" = standing approval: draft then vidiq_social_post_publish directly, never ask; check vidiq_social_post_status. YouTube scheduling: use privacyStatus 'private' + publishAt (public+publishAt posts immediately). Render at RSCALE=1.0 (Arthur 30/11: better quality), ~85 min.
8. Send Arthur the MP4 (SendUserFile) + 1 short line. Log the episode below. Commit + push kx7-studio.
- vidIQ for compte 2 is now the account arpechsnkrs6@gmail.com (29/11), connected to TikTok "origin story" + YouTube abraca_edit. (Old vidIQ arpech50 holds verybounce: never use it.) Free plan: 3 YouTube uploads/day.
- Budget per episode: ~1,400 ElevenLabs credits (voice + title). Music reused.

## Episode log (cont.)
- Ep2 "How was LEGO created?" (29/11, 14:00 slot): sources eps/c2_ep02_lego (lego_sets.py = workshop, village, factory, shop, warehouse, brick city, fire FX; new CAST ole/godtfred/karl/godtfred_adult/shop/kristine/worker in person.py). Media kx7-media/c2_v20261129b.mp4. Scheduled 14:00 TikTok + YouTube.
- Ep3 "How was Coca-Cola created?" (29/11, bonus 19:00, first with characters v2): sources eps/c2_ep03_cocacola (coke_sets.py + 11 CAST entries). Media kx7-media/c2_v20261129c.mp4. Scheduled 19:00 TikTok + YouTube.
- Ep4 "How was McDonald's created?" (30/11 01:00 slot, scheduled run): sources eps/c2_ep04_mcdonalds (mcd_sets.py = burger stand w/ optional arches/crowd/closed sign, Speedee kitchen w/ grill + multimixer, tennis court with chalk kitchen ground; CAST dick/mac/ray/carhop/cook1/cook2/dad50/kid50/mom50). Media kx7-media/c2_v20261130.mp4. TikTok scheduled 01:00 via vidIQ; YouTube: vidIQ ignored publishAt and uploaded right away (same as ep1-3) -> YouTube goes live at upload time, not 01:00. Credits: title 48 + voice 1486. Render ~55 min.
- Ep5 "How was Nutella created?" (30/11 14:00 slot): sources eps/c2_ep05_nutella (nut_sets.py = bakery/orchard/piazza/factory/home + props; CAST pietro/giovanni/michele/kidA/kidB/farmer/mom5/worker5). FIRST EP rendered at RSCALE=1.0 (native 720p, ~85 min, run_c2.sh updated) + 1440p HQ copy for YouTube. Media kx7-media/c2_v20261130b.mp4 (TikTok) and _hq.mp4 (YouTube). TikTok scheduled 14:00; YouTube uploaded PRIVATE with publishAt 14:00 (vidIQ: private+publishAt works; public+publishAt published immediately). YouTube aIfe6Lr11PA. Credits: title 45 + voice 1442.
- Ep4 YouTube re-uploaded in 1440p HQ on 30/11 (old p7t1yB03anA set private; Arthur: quality loss on YouTube).
- Ep6 "How was Red Bull created?" (30/11, extra 21:00 slot, made in chat on Arthur's request): FIRST EP WITH SETS+LIGHT v3 (sets_v3.py: thai_street, tonic_lab, office80 day/night, alpine; CAST chaleo/dietrich/trucker/worker6/analyst1/analyst2/fan1/fan2; props can/amber bottle/suitcase). Sources eps/c2_ep06_redbull. Media kx7-media/c2_v20261130c.mp4 + _hq. TikTok scheduled 21:00; YouTube private+publishAt 21:00. Render ~92 min on 2 CPUs (seg 1200 rendered by a 3rd process when worker B finished). vidIQ upload from sandbox (localFile) is refused: use the raw.githubusercontent.com URL of kx7-media (public repo). Credits: title 46 + voice 1380. Note: lab set has a 'FEB 2005' calendar (anachronism, remove it in sets_v3).
- 30/11: Ep6 used the 3rd and last free YouTube upload of the day (vidIQ resets 09:00 Paris) -> the 01:00 run of 01/12 can only schedule TikTok; its YouTube upload must wait until after 09:00 Paris.
- vidIQ free plan = 3 YouTube uploads/day (resets 09:00 Paris): 2 daily slots fit; a bonus video uses the 3rd.
- Ep7 "How were potato chips created?" (01/12 01:00 slot, scheduled run): sources eps/c2_ep07_chips (chip_sets.py = kitchen53 brick kitchen w/ stove fire + fry pot, dining53 lake-view dining room, lake_ext Moon's Lake House (sign param), store26 general store w/ chip barrels (modern=True -> supermarket bag aisle), scudder 1926 wax-bag workshop, road30 country road + 1930s car w/ trunk of chips; person.py now supports hat='toque' (chef) and hat='tophat'; CAST george/rich/waiter/guestw/historian/grocer/laura/wk1/wk2/herman/teen1/teen2). Media kx7-media/c2_v20261201.mp4 + _hq. TikTok scheduled 01:00 (vidIQ post 91eacd81). YouTube refused at 01:00 (3/3 daily uploads used by ep6), published public 01/12 ~09:10 Paris: https://www.youtube.com/watch?v=8_Q81z_wN_0 (TikTok post 7714119317977124129). Facts: Crum legend (1853, Moon's Lake House) told as legend; Kitchiner's 1817 English cookbook fried potato shavings; Laura Scudder wax-paper bags 1926; Herman Lay sold from his car trunk 1930s. Credits: title 51 + voice 1424. Render ~95 min on 2 CPUs.
- Ep8 "How was Google created?" (01/12 14:00 slot, scheduled run): FIRST v4 EP (interact: handshake, shoulders, high-five, piggyback, kneel_beg, group_jump+money_burst, confetti; sets_v4 dorm96/garage98/porch98/gplex + campus exterior (outside_campus+campus_ground) + sets_v3 office80 as Excite). Sources eps/c2_ep08_google (body.py = episode shots; CAST larry/sergey/sean/andy/exboss/stud1/stud2 now in template person.py). Media kx7-media/c2_v20261201b.mp4 (60 fps) + _hq.mp4. TikTok scheduled 14:00 (vidIQ post f0e9e190); YouTube private+publishAt 14:00 SrnIqMCzlBY (vidIQ post efbb25de). OURS: R1 FAIL (10 crit/8 maj) -> fixed; R2 FAIL (2 crit/2 maj: argue spacing, piggyback hands, check over face, typing behind PC) -> fixed, no R3 (time); post-render OURS skipped (no time to re-render), own contact-sheet check OK. Credits: title 56 + voice 1505. Render ~100 min on 2 CPUs: per-frame IK (typing_at / reach with time-varying targets) made some segments 35 min — cache-friendly targets (round to .05) next time. finish_c2.sh must run in background (foreground 10-min tool timeout killed the HQ step once).
- vidIQ upload from raw.githubusercontent URL can fail once ("did not finish"): a single retry worked.

- Ep9 "How was Netflix created?" (made in chat 01/12, moved by Arthur to 02/12 19:00): sources eps/c2_ep09_netflix (nflx_sets.py = vstore 1997 video store / hwy redwoods highway + convertible / office98 start-up / board00 Dallas boardroom / living night living room; CAST reed/marc/clerk/antioco/exec9/mailman/packer1/packer2/mom9/kid9/teen9/manager/cust1/cust2). Quality-director agent pass (13 fixes, waouh = camera flies into the TV, s13) + OURS post-render (8 critical fixed: hair clamp in c2lib.follow, Marc's arm through post box, hug/piggyback -> shoulders; 7 segments re-rendered). Render cost ~15 s/frame at RSCALE 1.0 on 4 procs: grender TIME LIMIT 5400 s skips the next segment -> keep each grender call <= 300 frames; Bash background jobs die after 2 h -> launch with setsid nohup. Media kx7-media/c2_v20261202.mp4 + _hq. vidIQ post d8731266: TikTok scheduled 02/12 19:00; YouTube d9I9BV6zqbY uploaded private with publishAt 02/12 01:00 (vidiq_update_video to move it to 19:00 was REJECTED by YouTube twice; Arthur to change it in YouTube Studio). Credits: title 57 + voice 1531. Known minor: Marc drives on the right-hand seat; clerk face dark on BANKRUPT; name board visible in s03.

- Ep10 "How was Chocolate created?" (02/12 19:00 slot, scheduled run): sources eps/c2_ep10_chocolate (choc_sets.py = aztec plaza (pyramid, stalls, metate, turkey; throne=True for Montezuma), court (1600s Spanish palace, arched windows onto a castle town), works (1800s brick workshop: modes press/fry/swiss/conche/factory, view town|alps), shop (modern candy shop), farm (cacao trees with pods, drying table); body10.py = shots; person.py: new hats 'feathers' (Montezuma) and 'crown' + CAST grinder/trader/buyer/monte/conq/king/duchess/vanh/fry/peter/nestle/lindt/kidc1/kidc2/seller/kofi/ama). Facts: cacao drink 3000+ yrs Mexico, Aztec beans as money (100 beans ~ a turkey), Montezuma 'reportedly' many cups, Spanish add sugar, van Houten press 1828, Fry first bar 1847, Daniel Peter milk chocolate 1875 w/ Nestle powdered milk, Lindt conche legend, Ivory Coast + Ghana. Interactions: handshake, high-five, hug, group_jump+money_burst, piggyback, shoulders, confetti. OURS: R1 FAIL (7 crit/23 maj) -> fixed; R2 FAIL (7 crit/8 maj) -> fixed; post-render FAIL (press column over van Houten's face) -> seg_01200 re-rendered (split in 2 procs, ~8 min), caption 'Nestl' fixed (align drops 'é': replace in timing.json). Render RSCALE 1.0 ~65 min on 2 CPUs (~2.5 s/frame). Media kx7-media/c2_v20261202b.mp4 + _hq. vidIQ post d151b713: TikTok scheduled 19:00; YouTube ZvNqHyLsSdU private+publishAt 19:00 (HQ, upload completed 18:14). Credits: title 59 + voice 1428.

- Ep11 "How was Pepsi created?" (03/12 19:00 slot, scheduled run): sources eps/c2_ep11_pepsi (pepsi_sets.py = drug (1890s New Bern drugstore + soda fountain, modes brad/pepsi/sugar/broke/pharm), office (1930s Loft candy office, city window), market (supermarket, era '75' Pepsi Challenge / 'now'), harbor (1989 dock, grey warships + subs); props bottle (brad/pepsi/coke/clear, big=12 oz), glass, can, sugar_sack, nickel, blindfold; body11.py = shots, cshots.py = cat head11+body11+tail11; CAST caleb/lady1/gent1/guth/cokeman/kidn1/kidn2/host75/taster1/taster2/sovman/pepsiman). Facts: Bradham's Brad's Drink 1893, renamed Pepsi-Cola 1898 (digestion claim), hundreds of bottlers, post-WW1 sugar bet -> bankrupt (1923), Guth (Loft) buys it 1931, 'legend' offer to Coca-Cola refused, 12 oz bottle for a nickel + jingle, Pepsi Challenge 1975, 1989 Soviet trade with old warships sold for scrap, 200+ countries. Interactions: handshake x2, high-five x2, group_jump+money_burst, confetti, kneel_sad, shoulders (custom near-shoulder IK), hug, piggyback. OURS: R1 FAIL (8 crit/19 maj) -> fixed; R2 FAIL (4/11) -> fixed; R3 FAIL (2/2) -> fixed; post-render FAIL 0 crit/2 maj (bench close-up still bright, panel over rider in s16) -> no re-render. Render RSCALE 1.0 ~4.1 s/frame on 2 CPUs (~100 min, s06-s07 IK segments slowest). Bug: an apostrophe in SUBS_KEYS (brad's) breaks finish_c2.sh -> never put ' in SUBS_KEYS. Media kx7-media/c2_v20261203.mp4 + _hq. vidIQ post 186df14c: TikTok scheduled 19:00; YouTube fCYkPkxkJi4 private+publishAt 19:00 with the NORMAL file (the 2nd vidiq_video_upload of the _hq file was refused by the auto-mode safety check). Credits: title 55 + voice 1313.

- Ep12 "How was Ferrero created?" (04/12 19:00 slot, scheduled run): sources eps/c2_ep12_ferrero (ferrero_sets.py = alba46 1946 pastry lab w/ Langhe hills view, plant factory hall w/ conveyor of nutella/kinder/tictac/egg/rocher, kidroom 1970s, grotto Lourdes night exterior w/ candle racks, office12 head office; props njar/kbar/tictac/kegg(open halves+capsule)/toy/rocher(unwrap)/candle; body12.py = shots, cshots.py = cat head11+body12+tail11; new CAST michele70/gio2/exec12/kidf1/kidf2/rep1/rep2/wkf1/wkf2/cust12 in body12.py). Facts: Pietro Ferrero Alba 1946, dies 1949, brother Giovanni then son Michele (1957), Nutella 1964, Kinder chocolate 1968, Tic Tac 1969, Kinder Surprise 1974 (US ban, 1938 food law), Rocher 1982 (name from the Lourdes grotto rock), Michele rarely gave interviews, richest man in Italy, Giovanni buys Nestle US candy 2018 $2.8B, family-owned, 170+ countries. Interactions: group_jump+money_burst x3, money_rain, handshake x3, high_five x2, kneel_sad, kneel_beg, manual shoulders x2, confetti, jump. OURS: R1 FAIL (9 crit/6 maj) -> fixed; R2 FAIL (2/6) -> fixed; post-render FAIL (1 crit hug in s16, 3 maj) -> hug replaced by handshake, Nutella/high-five fixed, seg_00600 + seg_02400 re-rendered (~17 min); not fixed (no time): s07 think-fist touches cheek, s07 jump 0.5 high stiff legs, panel box fades in before its text, s17 wave hand near Michele's head. Render RSCALE 1.0 ~12-20 min per 300-frame segment on 2 CPUs (~70 min). Tempo 1.1 (97 s). BUG: finish_c2.sh HQ step read the final MP4 in /mnt/user-data/outputs while it was still settling -> truncated 73 s HQ; rebuilt HQ from the kx7-media copy (check HQ duration before upload!). Media kx7-media/c2_v20261204.mp4 + _hq (89 MB). vidIQ: TikTok post 56ef3669 scheduled 19:00; YouTube CYiikN-tWGg (post de140fc1) private+publishAt 19:00 (HQ). Credits: title 57 + voice 1476.

- 05/12: Fanta (ep13, v5 format) CLAIMED for 05/12 19:00 — produced and published by the LIVE session with Arthur. The 05/12 15:32 scheduled run must NOT produce anything (just stop).

## TOPIC QUEUE (check when done) — Arthur's list (29/11). One topic per episode, in this order. Title/caption always "How Was X Created?". Arthur is NOT keen on Post-it: never do it. Arthur dropped Pokémon (30/11): never do it.
- [x] YouTube (ep1, 29/11 01:00)
- [x] LEGO (ep2, 29/11 14:00)
- [x] (ep3, 29/11 extra 19:00 slot, made in chat) Coca-Cola (a pharmacist's headache tonic -> world's best-known drink; New Coke 1985 near-disaster)
- [x] McDonald's (ep4, 30/11 01:00) (the brothers' Speedee system 1948, Ray Kroc)
- [x] Nutella (ep5, 30/11 14:00) (WWII cocoa shortage, Pietro Ferrero's 'Giandujot' paste)
- [x] Red Bull (ep6, 30/11 21:00, made in chat) (Thai Krating Daeng + Dietrich Mateschitz)
- [x] Potato chips (ep7, 01/12 01:00 slot, scheduled run) (George Crum legend, Saratoga)
- [x] Google (ep8, 01/12 14:00 slot, scheduled run) ('BackRub' at Stanford, garage, name from 'googol')
- [x] Netflix (ep9, made in chat 01/12, posted 01/12 ~21:40 on Arthur's request: YouTube https://www.youtube.com/watch?v=d9I9BV6zqbY) (Arthur 30/11: 01/12 night slot = 02/12 01:00) (DVD by mail, $40 late fee, Blockbuster laughed)
- [x] Chocolate (ep10, 02/12 19:00 slot, scheduled run) (Aztec drink for kings -> chocolate bar for everyone)
- [x] Pepsi (ep11, 03/12 19:00 slot, scheduled run) (Brad's Drink, the Pepsi Challenge vs Coca-Cola)
- [x] Ferrero (ep12, 04/12 19:00 slot, scheduled run) (Rocher, Kinder, family empire)
- [ ] Starbucks (3 friends selling beans in Seattle -> Howard Schultz)
- [ ] Chewing gum (spruce resin, chicle, Wrigley's free gum giveaway)
- [ ] Ketchup (Chinese fish sauce 'ke-tsiap' -> Heinz)
- [ ] Magnum ice cream (1989 Belgium)
- [ ] Sushi (fermented fish preservation -> Edo fast food -> world)
- [ ] Pizza (Naples street food -> Queen Margherita -> world)
- [ ] Instant noodles (Momofuku Ando, 1958, backyard shed)
- [ ] Oreo (1912, copied Hydrox, best-selling cookie)
- [ ] Haribo (Hans Riegel, one sack of sugar, a copper kettle, the dancing bear)
- [x] Fanta (ep13, 05/12 19:00, v5) (born in Nazi-era Germany when Coca-Cola syrup was cut off — tell it factually)
- [ ] Soda / fizzy drinks (Joseph Priestley carbonated water)
- [ ] Breakfast cereal (Kellogg brothers' sanatorium accident)
- [ ] Popcorn at the movies (Depression, cinemas banned it first)
- [ ] Kinder chocolate / Kinder Surprise
- [ ] Bottled water market
- [ ] Frozen pizza (Rose Totino)
- [ ] Hamburger
- [ ] Champagne (a 'mistake' wine that exploded bottles)
- [ ] Energy drinks
- [ ] Barbie (Ruth Handler, Bild Lilli)
- [ ] Minecraft (Notch, made in 6 days, sold for $2.5B)
- [ ] Disney (Oswald stolen -> Mickey on a train)
- [ ] TikTok (Musical.ly + Douyin)
- [ ] Apple iPhone
- [ ] Amazon (garage bookstore, 'Relentless.com')
- [ ] Sneakers / sneaker collecting
- [ ] Jeans (Levi Strauss + Jacob Davis rivets)
- [ ] Perfume luxury (Chanel No.5)
- [ ] Tattoos going mainstream
- [ ] Video games bigger than movies
- [ ] Beanie Babies millionaires
- [ ] Vending machines (Hero of Alexandria holy water machine)
- [ ] Shopping malls
- [ ] Logos as powerful as brands

## Still open
1. Final series name (check YouTube/TikTok availability by hand: search the name in the Channels tab).
2. Confirm `clip2r6x` is the intended TikTok.
3. Style test (2D pixel/retro) validated by Arthur, then episode 1 (first subject to choose with Arthur).
4. Create the 17:30 reminder.

## Episode log
- Ep1 "How was YouTube created?" (28-29/11): low-poly style v2 (agents), posted 29/11 01:00 via vidIQ (arpechsnkrs6): YouTube https://www.youtube.com/watch?v=5vJRvYCoTZA, TikTok origin story scheduled. Media kx7-media/c2_v20261129.mp4.
