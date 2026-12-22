# In My Town: Blender edition (22/12/2026)
Real 3D (Blender `bpy` 5.3, Cycles CPU, clay look). Only the voice costs ElevenLabs credits (~475): voice fBD19tfE58bkETeiwUoC, eleven_v4.
Pipeline: voice -> scribe words -> `prep.py 1.1` -> `CUTS` in shots.py -> `render.py i 360 8 .1,.7` (previews in out/) -> `render.py all <shots> 720 7` (frames, 12 fps) + same with extra arg `half` (in-between frames = true 24 fps) -> `post.py interp`, `post.py comp A B` -> `audio.py` (synth score + SFX + series music) -> mux.
- ~13-17 s/frame on 2 CPUs: 56 s video = ~6 h. Launch with `setsid nohup`; reruns skip finished frames.
- Optical-flow interpolation breaks on fast motion: render the `half` frames.
- Arthur: hates realistic humans (creepy) AND kawaii faces. Approved: small eyes, real nose, 4-finger hands, taller body (chars.py).
- Viral codes used: hook title frame 0, countdown pill, cut every ~2.3 s, reveal at 28 s, "PART 2?", whip into a pre-roll of shot 0 for a seamless loop.
