# Lessons — what works (vidIQ analysis 24/11/2026 of The Steps 6.1M, Always Carry a Chair 3.2M, Burgers Are Illegal 1.3M + outlier list)
- Length of hits: 98–162 s (median ~140 s). Target 100–150 s with a REAL plot, not only gags.
- Narration speed in hits: 125–165 wpm (2.1–2.75 words/s) — NOT faster. Ep3 (2.55 w/s) was fine. Ep4 at 1.3x (3.3 w/s) is above hits -> next eps: 2.6–3.0 w/s.
- Hook: frame 0 shows the rule VISIBLY (everyone carrying chairs / counter ticking) + big text of the rule; narration starts at 0.0 s with "In this town / In my world...".
- Diegetic counter/HUD (step counter, stars) = strong stakes meter; colour code (normal / red zero / special gold).
- Structure: rule -> 4-6 quick funny examples of town life -> "My name is X, I'm 12" + hero's flaw/exception -> recurring mysterious side character -> problem/discovery -> hypocritical villain (mayor/judge) -> clever plan -> climax with fast cuts (1–1.8 s) -> twist/reversal -> resolution + lingering emotional shot -> final line: emotional quote, second-person warning ("just in case you ever visit...") or unresolved mystery ("I still don't know who that kid is").
- Emotion beats gags: biggest hit is a sacrifice story (grandpa). Mix comedy + heart.
- Comment drivers: unresolved mystery character (=> Timmy as recurring "nobody knows what he did"), moral debate, "what would you do".
- Avg shot ~2.2 s; slower at the end for emotion.
- Captions: word-by-word pop, centre/lower-middle, white + black stroke; hits highlight KEYWORDS in yellow/cyan/red (propose to Arthur; he currently wants one colour).
- Hashtags hits use: #inthistown #animation #story (we never use roblox tags).

## Reviewer ep4 v2 (to apply from ep5)
- Every prop named in the narration (hat, cake, medal handed over) must be VISIBLE in every shot that mentions it; consistent costume across shots.
- No character interpenetration: keep >=0.6 units spacing; check close two-shots (grabs, waves).
- Villain reveal shots: 3/4 camera, medium distance, face visible. Never hide hero face on emotional beats (deep breath = face close-up).
- Close-ups: eyes at 30-40% height so captions (y .74) never cover faces.
- Stickers must match narration words exactly (first person: "ME" not "HIM"); no invented facts.
- Target 75-110 s; don't repeat the same payoff 3x (merge theft beats into a montage); main problem before 35 s.
- Audio: sidechain threshold .012 ratio 10, loudnorm then aresample=48000, limiter, -1.2 dB -> -14.4 LUFS, -1.3 dBTP.
- End-card hook for series continuity ("Ep 5: Timmy's 4 stars?").

## Ep5 "GTA 6 Broke My Town" (25/11) — pipeline that worked
- Agents: STORYBOARDER (per-shot must-see checklist, storyboard.md) -> DIRECTOR (replaces Arthur; judges keyframes kf/strip_sNN.png 15/50/85 %, PASS/FAIL + orders) x3 rounds -> render -> fresh FINAL REVIEWER (go/no-go, post-fixable vs rerender) -> re-render only affected 300-frame segments.
- Research files to reuse: research_craft.md (34 rules), motion_sets.md + motionlib.py (auto_blink, alive idle, talk_mouth lip-sync from voice.wav, birds/smoke; call with global time CUR_T).
- Arthur's taste: gaming must LOOK like gaming (light-grey gamepad in hands, game screen GTA-like full-frame with minimap/money/stars HUD); props must look real (school bus with windows/driver); every line visible on mute; each character gets own set; no sinking in furniture (seat y .05, z CZ+.45 on couch).
- Never draw real IP characters (Lucia) even if asked; gag through reactions. Avoid "GTA"/"LUCIA" in stickers (captions carry the words).
- Captions at SUBS_Y .80 keep faces clear; bubbles above heads with tail to cheek edge.
- Ending: loopable sting (glowing eyes + "7?!"), soft additive glow not flat discs.
- Timing: full render ~1h30 on 2 workers (+1 extra worker for last segment when one finishes early).
- Arthur (25/11): ep5 "beaucoup mieux", but STILL some sitting bugs (characters sinking into seats/objects). Next ep: every seat calibrated with a side-view test render (hips exactly on the seat top, feet on floor) before keyframes; director must check contacts at full size.

## Ep6 "Black Friday" (25/11)
- Countdown HUD (big round clock, synced to spoken numbers, red under 10) = strong retention device; keep a ticking SFX under it.
- No seated characters at all worked; remaining bugs were overlaps in depth (jump in front of a character, character inside a coffee table, arm inside a plush). Rule: keep 1+ unit clearance around every prop/character in the camera's line of sight; check with final reviewer at full size.
- Escalator/stairs: remove the side panel facing the camera, film 3/4 from high and far (fov ~40).
- Carrying a big object "bigger than me": hold it ABOVE the head, never in front/behind.
- Loop ending: last 0.4 s = exact copy of frame-0 composition.
- Always mkdir out/ before render (ep6 lost 1 run).

## ep7 concept note (25/11)
- Arthur saw the "6-7 is illegal" concept already done on TikTok -> rejected. Pick less obvious trends from research and twist them further. New ep7 = "Midnight Merge" (script ep7/script_merge.txt, flow n7f78nvRaqhPInJOXL6e).
- Arthur: stay ON brainrot (creatures + slang), not just a trend-inspired rule. "Midnight Merge" rejected. Current ep7 = "Brainrot Is Real" (ep7/script_brainrot.txt, flow cwr4A5rW1ylx9lEZwAdy).
- Arthur dropped brainrot (no real IP allowed). New ep7 = "Last To Leave The Bakery" (crashout host + mogging + locked in), script ep7/script_bakery.txt, flow SAVTZFEEEWl2RawZK3bG. Trends file: research_trends_nov2026.md (also Huss concept B1 = next candidate, post within ~7 days). Arthur can supply generic SFX on request (list in section C).
- Arthur wants looksmaxxing memes -> ep7 = "Jawline Election" (script ep7/script_jaw.txt, flow eua0tYqjuioDlez0F3BW). Bakery script kept as backup ep8. Looksmaxxing: mock adults only, no procedures, no rating kids faces.

## ep7 Jawline Election (25/11) lessons
- Arthur HATES 3D primitive "realistic" heads (looks like bubbles glued on). For a style switch, use HIS AI-made realistic images directly (chadimg/ panels) after a smoke POOF: normal cartoon -> POOF -> realistic still with slow push-in. No in-between.
- Meme audio clips Arthur sends (almost almost, phonk) can be mixed over narration; trim to end with the sentence.
- Never put inserted pauses that cut the end of a narration word; check t1 of last word before gap.
- Avoid single raised finger poses (reads as middle finger at phone size).
- Render at RSCALE=.75 (2.8 s/frame) to meet deadlines; image-based shots render fast.
- Always run python3 gsfx.py once early to catch syntax errors before finish.
- 26/11: Arthur: zaylento makes REAL stories, mostly "... except me" premises. Ep8 = "The Color Crystal" (ep8/script.txt, flow OYJB4a0Nbb0osRBvLPOb): new hero, best friend Leo, mayor as villain role, crystal machine conspiracy, comment CTA.
- ep8: grender writes BLACK frames on python exceptions -> ALWAYS grep ERR in render logs before finishing (missing poof() import caused black flashes). Yaw convention: yaw = atan2(dx, dz) of facing direction (yaw 0 faces +z toward default camera).

## Arthur standing rules (26/11 19:00)
- Delivery = ONLY the video file + a copy-paste TikTok description (no other text). Arthur posts himself (no computer; vidIQ upload blocked from sandbox). No AI label, no TikTok music.
- When idle: agents keep watching trends (trends_live.md, relaunched every 6 h via send_later). Voices/plates: download ElevenLabs files myself (network allowed now).

## ep9 "The Shadows" (26/11) lessons
- The renderer has REAL sun shadow maps. Living-shadow trick (ep9/shadow.py): caster_only() = invisible body that only casts a shadow; no_cast() = visible body with no shadow. Owner calm + caster in a different pose = shadow acting on its own.
- Readable wall-shadow gags: LOW side sun (y ~.28), wall 1.5-2.5 u behind, caster in PROFILE (yaw +-PI/2) so the silhouette shows arm-to-mouth / tongue; add a 2D white eye on the wall shadow (wall_eye). Frontal casters read as blobs.
- Standing "shadow people": shadow_cast(nm) all-dark copy + 'sleep' expr + 2D glowing eyes (eyes2d / rings2d for Otto's glasses).
- Plates: textures must be float RGBA 0..1 (uint8 makes a white wall). plate9() with no_cast.
- Contact sheets every ~1 s at RSCALE .5 (sheet.py, 4 procs, ~1 min) caught: cameras inside audiences, props covering faces, capsule-ended clock faces looking like balls (use flat ellipsoids).
- Arthur 26/11: watch ElevenLabs credits -> 1 voice take + 1 image per plate only.
- 27/11: Arthur's pixel "Agence Verybounce" page = https://claude.ai/artifact/6LrGfJuWG7FCenzT9tt7AR. At EVERY production step update db doc agency/live (ArtifactData update, if_version) : agents.{trend,script,director,voice,anim,render,review,publish}.{state: idle|busy|wait|done, text, progress}, episode{title,stage,publish,progress}, yesterday{views,likeRate,subs}, log[] (newest first), updated.
- 27/11 CREDIT RULES (Arthur): never exceed ElevenLabs plan. 27/11 19h40: 40,408 / 122,098 used (81,690 left), reset ~24 Dec. Budget per episode <= 2,500 credits: 1 voice take only, max 1 new plate (reuse plates from ep9/ep10 first), no video generation, no retries. Before every generation call account_get_usage; if remaining < 10,000 -> no new plates, voice only; if remaining < 3,000 -> stop and tell Arthur. vidIQ: only free actions (upload/publish/status); NO paid searches (25 credits left until 24 Dec).
- 27/11 20h05 Arthur worries about CLAUDE usage limits. Plan proposed: trend watch once a day only (inside 17:30 production), no extra agents except one final reviewer, short replies. Pending Arthur's OK on reducing trend watch (deleting the 6h chain was refused by the safety check; if he agrees, simply do NOT reschedule it when it next fires).
- 30/11 (lighting v3): frames looked flat because of key/fill ~1.3 with no practical light, walls as bright as faces and no depth. The fix was a renderer post-pass (light3.py: rim, key pool, auto point lights from emissives, beams, haze, filmic grade), not more props. Moving AO/DOF/bloom to half/quarter resolution paid for it (0 % render cost). Judge looks at RSCALE 1.0 next to the old frame (LIGHT3=0): small tweaks are invisible at thumbnail size. A fresh c2_new_ep.sh dir had crashed because template person.py was v1, so always smoke-test the template after changing it.

## YouTube 0 views (01/12)
- Ep6 Red Bull made 0 views on YouTube; Arthur deleted and re-uploaded it several times, still 0, then deleted it. McDonald's (ep4) was also uploaded twice (original + HQ re-upload) and is no longer on the channel.
- Rule: NEVER re-upload the same file to YouTube (deleted or not). YouTube recognises the identical video and does not push it again (duplicate / repetitive content), and it can slow down the whole channel. If a video flops, make a NEW cut (new hook/first 2 s, new title, new thumbnail frame) instead of re-uploading. Only upload a "HQ re-upload" if the first one is deleted within minutes and never got views.
- Before blaming the content: check privacy (a 'private + publishAt' upload that never went public = 0 views by definition), and wait 12–24 h (Shorts are tested in waves).

## ep14 Minecraft (05/12) lessons
- Arm poses: armL/armR yaw (2nd value) is POSITIVE = outward for both arms. A negative armL yaw (e.g. armL=(2.5,-.8,.3)) swings the arm across the face (Fanta/old shrug poses with -.6 at low pitch are OK; never for raised arms).
- Captions SUBS_Y .64 sit on beards/mouths in close-ups: use .72 (chest) and .76 on hook/loop windows.
- money_burst adds +1.8 to the source y: pass y -.3 to spawn at ~1.5 (desk). For a hook frame 0 with flying cash, use burst time lt+.35 (no max()) so the loop end rebuilds exactly the frame-0 state.
- Window glare strips (sets_v4.window_wall glare=True) read as broken poles on big windows: glare=False on wide glass walls; pendant(beam=0) if beams look like rods.
- Outdoor scenes: check the sun side (V3.TROPIC sun put faces in shadow in blockworld); a dict copy of TROPIC with sun=(.42,.78,.45) + manual sun_col/fill lights the faces.
- Never run two finish_v5.sh at once (the old HQ ffmpeg was still reading cap.mp4): kill old ffmpeg first.
- Topic: Arthur wants topics with stronger built-in curiosity; run a topic scout (demand = big Shorts on the same story) before picking.
- 06/12 ep15: grender.py had a 5400 s TIME LIMIT per worker: on a NATIVE 1080 render (≈8 s/frame) worker A stopped after 2 segments and the missing segment only restarted at pass 2 (+40 min). Limit raised to 12000 s in the template. If a worker logs TIME LIMIT, start `python3 grender.py <seg> <seg+300>` by hand at once (and stop run_c2.sh first: its pass loop deletes *.part.mp4).

## ep17 Disney (08/12) lessons
- The 15:32 run is too late for a NATIVE 1080 render of ~58 s on 2 CPUs: ~45 min per 300-frame segment, 3 segments per worker -> render ends ~1h50 after launch; even launched at 16:51 the post went out ~19:40. Launch the render <= 16:15 (reuse an existing hook set, write shots straight away) or move the task start earlier.
- stage91 flashes(z=.8) and the crowd=True flashes sit right in front of the lens on close shots: on stage close-ups use crowd=False and flashes z -2.2/-3.3.
- People "behind a desk" must stand at z < desk back edge (desk box z range), otherwise they are inside it; artists at a drawing desk: put them BEHIND the desk facing camera, paper flat on the desk, pencil tip on the paper.
- Held sheets (PAPERP) at y 1.95 cover the mouth: use y ~1.72.
- Emissive wall screens in bright boardrooms: em .4, not 1.1 (blown to white).

## ep19 Instant noodles (10/12) lessons
- V3.kettle is a 0.9 m boiler drum with a glowing burner ring, not a hand kettle: use kettle19() (body19.py) for a held kettle.
- In M(col, gloss, em) the 3rd arg is EMISSION: steam ellipsoids with it render as glowing white balls. Use thin caps (wisps) or no steam.
- Workers at a bench against the back wall must stand BEHIND the bench facing camera (z < bench back edge); never place them in front reaching backwards.
- Holo panels with top=10 always land in the 15–28 % band: keep faces below ~30 % of frame height in panel shots.
- Overhead close shots of white shirts on yellow benches blow out: expo .78 there. Captions .72 still hit faces on low medium shots (s14): keep faces above y .55 when captions run.
- Run OURS pre-render right after the first peeks (it took 10 min) and start the NATIVE render by ~16:00: 7 segments (60 s) finished 18:13 on 2 CPUs.

## ep22 Jeans (13/12) lessons
- I.confetti pieces cast dark shadow blotches on faces in close two-shots: spawn the burst behind the people (z -1.6) or skip it on close shots.
- pan_big word size 110 in a 130-px holo cuts the letters' bottoms: use bsz <= 86 with height 140.
- person.py round glasses stick out of the face in 3/4/profile views (OURS fix: rims at front_z + .008, cx .078, radius .05) — apply before the next ep with glasses.
- Render timing: 55 s NATIVE = 6 segments, ~38-40 min each on 2 CPUs; render started 15:50 -> ALLDONE 18:26. A last segment full of close-ups can take 55 min: the tail worker decides the end time.
- Facts: popular numbers ('$68 patent fee', '200 pairs') were not in any source read -> left out of the script.

## ep23 Champagne (14/12) lessons
- A 191-word script read by fBD19 at [excited] = 78 s raw; prep_voice with gap threshold .22 / keep .1 s + tempo 1.21 -> 59.6 s. Keep scripts <= 185 words.
- Wd(shot, 'a'/'the', d, nth): count the nth carefully — OURS caught 2 cuts landing on the wrong 'a'/'the'.
- Cross-body reach (right hand to a target on the left of the body) fails silently: use the near-side hand (toasts, clinks).
- Bubbles inside an opaque bottle are invisible: put them just in front of the glass surface (z + r + .02).
- Render 15:56 -> 17:55 for 60 s NATIVE on 2 CPUs (~38 min/segment); peeks + OURS R1 done in ~25 min by reusing the jeans template structure.

## ep24 Adidas vs Puma (15/12) lessons
- MEMORY: 3 NATIVE grender workers at once get OOM-killed (each 0.9-1.8 GB + ffmpeg): never run more than 2 render processes (no extra peeks/OURS sheets during a 2-worker render either if avoidable).
- grender imports cshots once: editing body files during a render changes nothing for running workers; delete the affected segments and re-render them with new processes.
- I.reach with a target that moves every frame (sin wobble) can flip between two IK solutions -> the held prop jumps frame to frame. Use a constant target for held-prop hook poses and check 4-6 consecutive frames (0, .5, 1, 1.5, 2 s).
- A red prop held against a red shirt disappears: give held props a contrasting colour (white sneaker with a red sole).
- `finish_c2.sh` can take > 10 min (TikTok + 1440p HQ): run it with nohup, never in a foreground call with a 10-min timeout (the HQ export was killed once).

## ep26 Nintendo (17/12) lessons
- stbox needs a cached texture (stimg(key, fn)), never a raw PIL image from SX._sign_img: it crashed the render at the first frame using it.
- When you change a shot after the render started, every segment that contains part of that shot must be re-rendered (seg_00900 kept the old s12 camera -> 0.4 s camera pop at 39.6 s). Check which segments a shot spans (t*30/300) before deleting.
- The 15:32 run really starts at 15:32 Paris: voice at 15:35, render launched 15:49 after OURS R1 -> ALLDONE 18:12. Starting the render before OURS (then stopping it) wasted nothing; OURS R1 + fixes took ~12 min.
- Light-coloured hair/shirts ('#e4e4e4', '#e8e8ea') blow out under light v4: use mid greys (#b4b4ba, #a8b8ca).

## ep27 Samsung (18/12) lessons
- Thin props (dried fish) must be flat FACING the camera (ellipsoid thin in z, not x) or they read as a stick; hold them up beside the face for frame 0.
- store26 shop at expo 1.15-1.25 + key light .9 blows faces white: SHOP expo .92, key .65, hook 1.0. Fire yard shots need expo ~.75 (fire light 1.1).
- Hand-local axes of `hand(h, side, off)` point along the arm: build long held tools (sledgehammer) from world-space directions between the two hands, and reach both hands to one target at chest height for a wind-up.
- person() returns h['head'] (centre): a headband sits at head y + .3 (at +.1 it covers the eyes).
- Container clock is right: voice 15:36, render 15:49 (after OURS R1 restart) -> ALLDONE 17:51 for 57.5 s NATIVE (6 segments, ~40 min each).
