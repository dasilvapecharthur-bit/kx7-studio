# START — read this first (single entry point)

This vault/repo is Arthur's video studio. Any Claude account that reads this file can run it without Arthur re-explaining anything.

## Who / what
- Arthur, French student. Reply in **very short French** (3–6 words per sentence, no filler, tools first, no narration).
- Goal: earn a living from animated TikTok + YouTube Shorts.
- Product: one **3D animated story** per day ("In this town…", hero Otto), English narration, ≥ 90 s, currently **Christmas horror**.

## STYLE (Arthur 29/11 — applies to ALL accounts)
- The approved visual style is now **[[STYLE_C2]]** (low-poly faceted characters, night city sets, holo panels, slam title intro, word-by-word captions). Read STYLE_C2.md + the images in `style_c2/` and reuse the code in `eps/c2_ep01_youtube/`. Each account keeps its own concept/story but uses this style. This replaces the older "3D engine Otto" look and the hard rule below about style.

## Which account am I? → open your file
- Arthur tells you in the first message which file is yours: [[accounts/compte1]] or [[accounts/compte2]].
- That file has YOUR channels, schedule and series. Never post to another account's channels.

## Order of reading
1. This file.
2. Your account file in `accounts/`.
3. [[PROMPT]] — the exact production method (3D engine, step by step). It wins over anything else.
4. [[GUIDE]] — publishing, budgets, IDs, rules.
5. [[lessons]] — mistakes not to repeat.
6. Optional: [[growth_report]], [[trends_live]].

## Setup (first message of a new conversation)
1. add_repo `dasilvapecharthur-bit/kx7-studio` (push), clone to `/home/claude/kx7-studio`.
2. `bash /home/claude/kx7-studio/restore.sh` → must print RESTORED.
3. Read the files above.
4. Check connectors: ElevenLabs (voice), vidIQ (publishing), Windsor (stats). If one is missing, tell Arthur which one in one line.
5. Create the daily reminder described in your account file (send_later, Paris time).

## Hard rules (all accounts)
- Style = **3D engine animation** (eps/ep11_full, eps/ep12_3d). Never AI-image slideshows, never Ken Burns, never fusion/simulation videos.
- Arthur sees every video before noon (send it with SendUserFile + description to copy).
- ElevenLabs: 1 voice take per episode, no retries. Respect the budget in GUIDE.
- Keep Claude usage low: no extra agents, 1 contact sheet, short answers.
- After any change to the method, update these files and `git push` (Arthur's Obsidian syncs this repo every 10 min).
- Two accounts must **never post the same video** (YouTube flags repeated content). Each account has its own series and stories.

## Where things are
| Path | What |
|---|---|
| `accounts/` | one file per Claude account / channel pair |
| `PROMPT.md` | full production method |
| `GUIDE.md` | publishing, IDs, budgets, episode log |
| `lessons.md` | do / don't |
| `eps/` | finished episodes (ep11_full = template, ep12_3d = Advent) |
| `engine/`, `deps/`, `pipeline/` | 3D engine + libs (restored by restore.sh) |
| `kx7-media` repo | public MP4s used for vidIQ upload |
