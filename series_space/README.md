# Space Stories — kinetic-typography series (Arthur 19/12: "on arrête tout", new format)

Reproduces the look of Arthur's reference TikTok (cosmo_vibess style: red/black, one huge Anton word per beat, DejaVu subtitle, duotone red photos, white-flash + impact-zoom cuts, letter glint, starfield/ECG/waves/rings/battery/counters, occlusion discs). English, vertical 1080x1920, 30 fps, 60–90 s.
The reference video itself is NOT in the repo (third-party content). Its analysis is in spec/STYLE_SPEC.md.

## Pipeline per episode (~1 h 15)
1. Topic + research + script (agent: researcher+scriptwriter) → SCRIPT.md with facts → sources, 165–200 words, 30–40 beats.
2. Voice: ElevenLabs creative_generate_speech, voice 8BNZXqdnYLBqxWWAuQYn (Jason Abadi, deep documentary), eleven_v4, 1 take, prompt starts "[calm, deep documentary narration]".
3. Word timings: ElevenLabs creative_transcribe_audio (eleven_scribe_v1) connect_from the speech node → words.json; `python3 timeline.py` (skips [tags]) → timeline.json.
4. Music: ElevenLabs music eleven_music_v2_5, instrumental, 90 s, prompt in ep01 notes (organ+piano, 70 BPM, minor, swells at 30/60 s). The reference's own track is NOT licensed for us: original look-alike only. On TikTok Arthur may swap in a trending sound in-app (TikTok-only licence).
5. Images (7–8): Canva generate-image (PORTRAIT_9_16) → create-design with the media ids → export-design PNG; export-download.canva.com is blocked from the sandbox, so pass each export URL to ElevenLabs creative_attach_reference_file and download its thumbnail (1024x1820) from elevenlabsusercontent.com. Or ElevenLabs creative_generate_image (seedream-5-pro, 9:16) directly (1152x2048).
6. beats.py = storyboard (fragment, BIG, subtitle, bg red/space/black/photo/streaks, image key, elements, fx). Elements: planet_arc/planet_low/planet_mid, rings, ecg, ecg_end, flatline, waves, waves_white, progress, progress_full, battery:a:b, card, card2, numbers, disc, img_top. fx: metal, count:a:b:suffix, glitch, rgb_end, strike, behind, white.
7. `python3 peek.py t1 t2 ...` to check; render 2 processes `python3 render.py 0 N/2` / `N/2 N` (~10 fps each, ~2 min); `python3 mix.py <dur>` + loudnorm (-14 LUFS); ffmpeg mux crf 16.
8. QC agent compares with the reference + checks safe zones (text 15–75 % height, right edge ≤ 940 px), sync, loudness, facts.

## Connector status (19/12)
- invideo: connected but FREE plan (20 credits, generation refused: free_generation_gate). Editing/motion free but not used.
- Canva: images generated + exported (see step 5).
- Runway: NOT connected in this session (no tools).
- ElevenLabs: voice, music, transcription, images.

## YouTube 16:9 (Arthur 19/12)
- `render_yt.py` = same renderer at 1920x1080 (layout like the original reference: word centred ~y 470, image left / word right for img_top, planet right for planet_low). Frames to frames_yt/. `peek_yt.py` for checks.
- Loudness (Arthur: "le son est pas assez fort"): music 23.5 dB under full scale (`python3 mix.py <dur> <music> 23.5`, ducking .22), master ≈ −11 LUFS, peak −0.6 dBFS (volume + alimiter level=0; loudnorm single pass undershoots).
- Arthur's synth track (@drenchrome TikTok) looped 3.70→24.80 s with 60 ms crossfades (music_loop.wav). Not licensed: Content ID / mute risk; safe version uses the generated music.

## v2 "dynamic" pipeline (ep02 Usain Bolt, 19/12) — USE THIS FROM NOW ON (ep02_bolt/)
Arthur: "plus dynamique, mets la dose à fond". A critic agent listed the upgrades; implemented in `render2.py` (FMT=yt 1920x1080 or FMT=tt 1080x1920, same beats):
- AI video backgrounds: 8 clips via ElevenLabs `creative_generate_video` model **ltx-v2-fast** (1,454 credits full / ~727 with MCP discount, no confirmation needed; seedance-v2.5 = 14k, too expensive). Silhouettes / no faces / no logos (real athletes = no likeness). Duotone red LUT, slow-mo .55x, ping-pong, flip on odd beats.
- Camera on every scene (zoom 1→1.08, ±1.2° rotation, drift, mid-beat punch-in when T>2 s), parallax text, per-letter kinetic entrances (up/pop/wipe/slam), white sweep, exit scale.
- Transitions: impact flash-zoom, whip-pan (warpAffine, never np.roll), zoom-through, glitch, black dip. Shakes on slam/impact.
- Overlays: speed lines, embers, sparks, camera flashes, light leaks (glow at 1/8 res — full-res Gaussian σ250 froze the render), anamorphic flare, grain, scratches, vignette .30.
- Motifs: bignum (ghost giant number, numpy alpha), ticker, lanes, spine, legbars, medal(s), results board, nuggets, stopwatch ring, stamp, ECG, check, speed bar.
- Keyword sync: each big word appears when its word is spoken (KW from words_t.json matching the BIG word, else the first CAPS word); before it a small lead-in of the 3 previous words.
- Subtitles uppercase 40–44 px, light with stroke on a dark pill.
- Voice: ElevenLabs Cassius n1B7UeEflN4Q3sCsoNW6 eleven_v4 with tags ([energetic...], [whispers], [shouting]); `prep.py 1.12` (gaps > .24 s trimmed, tempo 1.12) remaps word timings.
- Music: eleven_music_v2_5 epic trap; edited so its drop lands on the climax (music_edit in mix notes); SFX from ElevenLabs sfx (whoosh/impact/riser/pistol/crowd/shutter/glitch/tick) placed per beat with ±8 % pitch/±3 dB variation (`mix2.py`); master ≈ −12 LUFS, TP −1.
- Render ≈ 2 fps per process at 1080p (2 processes ≈ 18 min per format).
- 19/12 v2 Bolt: Arthur wants HIS synth track (@drenchrome loop, scratch m2/loop.npy 3.70→24.80 s) under every video: `python3 mix2.py music_synth.wav 21` (music only ~3 dB under the voice before ducking) → ≈ −12 LUFS. Real photos of the athlete are NOT used (agency copyright + no real-person photos): AI silhouettes instead (ElevenLabs seedream-5-pro 16:9: iconic pointing pose backlit by a giant floodlight, sprint side view, finish-line arms wide); renderer reads stills from img/<key>.png like clips; text moved to the lower third on silhouette beats so the figure stays visible. Final encode: crf 19 + maxrate 14M (crf 17 gave ~295 MB files).
- 19/12 v3 Bolt: waving Jamaica flag (procedural, cv2.remap wave + fold shading; elements flag_big / flag_small) on JAMAICA, KINGSTON, GOLD, final 9.58, FOLLOW; race scoreboard overlay (flag + 'BOLT JAM · 100 M', timer counting 0.00→9.58 s from BANG to the 9.58 beat, then WR badge); subtitles '9.58 → SECONDS · WORLD RECORD'. Music louder (Arthur): `mix2.py music_synth.wav 15.5` with DUCK 2 dB → music ≈ voice level, master −12 LUFS.
