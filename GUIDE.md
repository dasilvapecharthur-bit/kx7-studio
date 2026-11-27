# KX7 Studio: guide for a new conversation

Arthur speaks French. Reply in short, terse French (3–6 words per sentence, no filler, run the tools first, no narration).
Goal: live off TikTok @verybounce and YouTube "verybounce" (@verybouncee).

## Restore the layout (first message)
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
- Length over 60 s; long is fine. The weak point is like rate (2–6 %, target 8 % or more).
- Horror at the level of "Shadows" (ep9) works well. Arthur disliked Echo (ep10).
- Mia is Otto's best friend, NOT his sister. His sister is Lou (cast 'sis').
- No Roblox. Original cast: Otto (green beanie, orange pompom, round glasses), Mrs. Pepper, Timmy, the judge, his family.

## Budget (never exceed)
- **ElevenLabs:** check `account_get_usage` before each generation.
  - Max 2,500 credits per episode: 1 voice take (generations_count 1), reuse existing plates.
  - Below 10K left: voice only. Below 3K: stop and tell Arthur.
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
3. **Shots:** build `cshots.py`:
   ```
   cat cshots_head.py helpers9.py extra.py <x>shots_body.py cshots_tail.py > cshots.py
   ```
   Then make 1 contact sheet with `sheet.py`. Fix any camera inside a head or any face seen from behind.
4. **Render:** `run_all.sh` (RSCALE .75, 300-frame segments, 2 workers), then `gsfx.py`, then `finish5.sh`.
   - Check the logs: no ERR anywhere, and finish.log must say "FINAL READY".
5. **Plates:** the ElevenLabs flow cfqX8gXBpojNSqYUdce7 (gpt-image-2.5-sunburst) has the reference node ZmwnkuzDYsSVWsQBUDqf.
   - Load plates as float RGBA via `plate9()`.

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
