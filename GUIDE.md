# KX7 Studio: guide for a new conversation

Arthur speaks French. Reply in short, terse French (3–6 words per sentence, no filler, run the tools first, no narration).
Goal: live off TikTok @verybounce and YouTube "verybounce" (@verybouncee).

## Restore the layout (first message)
Run `bash restore.sh` (recreates v3, ep3/ep4/ep8 libs, subs, music, plates). Template episode: eps/ep11_full. Read PROMPT.md.
```
cd /home/claude && git clone <kx7-studio> kx7-studio
cp -r kx7-studio/engine /home/claude/v3
mkdir -p /home/claude/assets && cp kx7-studio/assets/bg_music.mp3 /home/claude/assets/
git clone https://github.com/dasilvapecharthur-bit/kx7-media /home/claude/kx7-media
```
New episode N: `mkdir /home/claude/epN && cp kx7-studio/pipeline/* kx7-studio/plates/* /home/claude/epN/`.
Use eps/ep11 as the template (script.py + *shots_body.py).

## Hard rules
- One episode per day, published at **02:00 Paris** on TikTok and YouTube Shorts. Never ask Arthur anything before posting.
- Send Arthur only the video and a copy-paste description.
- NEVER fusion or simulation videos (they get demonetised and banned).
- Themes (Arthur 28/11): Christmas horror. Minimum length 1:30 (90 s). Arthur wants to see each video before noon.
- Length over 60 s; long is fine. The weak point is like rate (2–6 %, target 8 % or more).
- Horror at the level of "Shadows" (ep9) works well. Arthur disliked Echo (ep10).
- Mia is Otto's best friend, NOT his sister. His sister is Lou (cast 'sis').
- No Roblox. Original cast: Otto (green beanie, orange pompom, round glasses), Mrs. Pepper, Timmy, the judge, his family.

## Budget (never exceed)
- **ElevenLabs:** check `account_get_usage` before each generation.
  - Max 6,000 credits per episode (Arthur 28/11): 1 voice take + ~12 AI images (generations_count 1, no retries).
  - Below 6K left: stop and tell Arthur (he can connect another ElevenLabs account; then copy the Otto reference image and the voice to it).
  - Resets on the 24th of each month.
- **Claude usage:** weekly limit resets Thursday 14:00.
  - No extra agents and no reviewer agent.
  - 1 contact sheet per episode. Few page updates. Short replies.
- **vidIQ:** free actions only (upload, draft, publish, status).

## Production (see lessons.md)
1. **Script:** `script.py` with `[sNN]` markers, about 3.7 words/s.
2. **Voice:** `creative_generate_speech` with voice fBD19tfE58bkETeiwUoC, eleven_v4, generations_count 1.
   - Get the signed URL via `creative_get_generations`, then download it with curl.
   - Run `prep_voice.py TEMPO` (about 1.15), then `align5.py`, which writes timing.json.
3. **Shots — NEW STYLE since 28/11 (Arthur): AI cartoon images, no more 3D primitives.**
   - Arthur found the primitive renderer not smooth / not pro. Each shot is now one AI still in a high-end 3D animated feature film look, animated by `pipeline/aishots.py`.
   - Images: flow cfqX8gXBpojNSqYUdce7, model gpt-image-2.5-sunburst, wired to the character reference node ZmwnkuzDYsSVWsQBUDqf (keeps Otto consistent).
     Set the node to **aspect_ratio 9:16** with `creative_update_node` (the default 16:9 crops badly). generations_count 1, never retry. About 430 credits per image.
   - Prompt pattern: "Vertical 9:16 frame from a high-end 3D animated feature film. <characters from the reference + costume> <action, emotion, place, light>. Expressive faces, appealing stylized proportions, cinematic colour grading, no text."
   - About 12 images per episode, one per story beat (each held ~6–10 s with a camera move). Faces visible, no text in the image.
   - Download each image into `epN/img/sNN.png`, then write `epN/shots.json`: `{"shots":[{"id":"s01","t":0.0,"img":"img/s01.png","move":"push"}, ...]}` with t from timing.json.
     Moves: push, pull, panL, panR, up, down, still, drift. `"shake": 0.3` for scares/impacts, `"cut": "flash"` or `"hard"` on shocks (default is a smooth dissolve).
   - `cp kx7-studio/pipeline/aishots.py epN/cshots.py`. Renders at ~0.02 s/frame, so no RSCALE and no contact sheet needed; check 3 frames instead.
4. **Render:** `run_all.sh` (300-frame segments, 2 workers), then `gsfx.py`, then `finish5.sh`.
   - Fix the paths in run_all.sh, grender.py and finish5.sh from ep11 to epN.
   - Check the logs: no ERR anywhere, and finish.log must say "FINAL READY".
5. **Old 3D engine:** kept in engine/ and eps/ as a backup only.

## Publishing (fully automatic)
1. Copy the MP4 to `/home/claude/kx7-media/vYYYYMMDD.mp4`, then git push.
2. `vidiq_video_upload(url=https://raw.githubusercontent.com/dasilvapecharthur-bit/kx7-media/main/vYYYYMMDD.mp4)`.
3. `vidiq_social_post_draft_create`, then `vidiq_social_post_publish` with publishAt `YYYY-MM-DDT02:00:00+01:00`:
   - **TikTok** account `_000YD6irhYJ53XIGSxg4ir7IjZTYnsgc16d`: PUBLIC_TO_EVERYONE, allowComment true, isAiGenerated false, musicUsageConfirmed true.
   - **YouTube** account `UC1oyyoQlP6sLE_lyCL2YNyA`: privacyStatus public, title with #shorts. Limit: 3 uploads per day.
4. To cancel a scheduled post: `vidiq_social_post_draft_update` with replaceScheduled true.
5. Description format: "In this town, … except mine 🪞 Would YOU …? #inthistown #horrorstory #animation".

## Daily reminder (recreate in the new conversation)
- `send_later` at **17:30 Paris** with this message: "KX7 daily: produce tonight's episode per GUIDE.md, schedule it for 02:00, send Arthur the video plus description, then reschedule this reminder for tomorrow 17:30 Paris."
- Each run reschedules the next one.

## Agency page
- Pixel page: https://claude.ai/artifact/6LrGfJuWG7FCenzT9tt7AR
- Doc `agency/live` holds: agents.{trend,script,director,voice,anim,render,review,publish}.{state,text,progress}, episode{title,stage,publish,progress}, yesterday{views,likeRate,subs}, log[], updated.
- Update it via ArtifactData `update` with if_version. Do this at most 2 times per episode.

## Analytics
- Windsor.ai `get_data` (tiktok_organic / youtube): last 30 days only.
- Windsor's YouTube upload is broken (rate-limited), so use vidIQ instead.

## Do not
- Do not upload to anonymous public file hosts.
- Do not try to get around a refused action.

## Files
- `lessons.md`: lessons from each episode.
- `trends_live.md`: upcoming premises (Advent Doors 1 Dec, Letters From Future Me 4–8 Dec, Footprints That Walk Tomorrow).
- `growth_report.md`: analytics.
- **Posted episodes:**
  - ep9 Shadows: posted 27/11.
  - ep10 Echo: cancelled, left as a draft.
  - ep11 Mirror: scheduled for 28/11 02:00.
  - ep12 Advent (first AI-image episode, 95.7 s): rendered 28/11 morning, in kx7-media as v20261129.mp4, sent to Arthur for review. Publish it for 29/11 02:00 once he OKs it; the 17:30 run of 28/11 should not make another episode for 29/11.
