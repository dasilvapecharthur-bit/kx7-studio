# series_blocks : "In this town" blocky 3D style (22/12/2026)
Three.js 0.170 in headless Chromium (SwiftShader), native 1080x1920, 30 fps, ~0.7 s/frame with 2 processes: a 95 s film renders in ~35 min. MUCH faster than Blender. Use this for new episodes.
- engine.js: people (class P: styles, faces, poses), builder B, sky, post (AO + grade). world.js: town, stadium, crane, shoebox, classroom, poster. shots.js: one `shot(t, setup)` per cut.
- drive.js: `peek t1,t2` stills in pk2/ (mkdir first), `r from to [dir]` frames. post.py: captions + shakes + encode. audio.py: full score + SFX (numpy). tight.py: silence trim + tempo 1.07 + second voice.
- Voice: "Max - Energetic Creator" wjSx1htPXMhP5clAfXOT, eleven_v4 (chosen by Arthur 22/12). ~800 credits for 95 s.
- npm i three@0.170.0 @fontsource/lilita-one. words.json must also be copied to w2.json.
- Script recipe: absurd rule, tiers, "and me?", humiliation, everything changes, status flip, dark twist, loop.
- To replace a shot: render its frames into fr2/ (post.py prefers fr2 over fr).

## ep02_mary : DARK version (Arthur 22/12: darker, more light play, bigger surreal details, organic monster, base series music)
- engine.js here = night version (bloom, film grade, FogExp2, crooked houses, dead trees). monster.js = organic giant (sculpted skull, teeth, hair strands, limbs rebuilt per frame; poses stand()/crawl()). world.js adds moon, mist, beam, lantern, ornate frame, cloth with hands pushing.
- Lake reflections = whole set duplicated with scale.y=-1 under a transparent water plane.
- Music = assets/bg_music.mp3 (series base music) for the whole film, muffled only on 4 beats. 24 fps, ~0.75 s/frame.
- Final export: keep under ~200 MB (maxrate 15M) for phone upload.
