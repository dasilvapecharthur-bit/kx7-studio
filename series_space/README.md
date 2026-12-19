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
