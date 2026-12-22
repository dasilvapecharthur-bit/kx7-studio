# START — read this first (single entry point)

This vault/repo is Arthur's video studio. Any Claude account that reads this file can run it without Arthur re-explaining anything.

## Who / what
- Arthur, French student. Reply in **very short French** (3–6 words per sentence, no filler, tools first, no narration).
- Goal: earn a living from animated TikTok + YouTube Shorts.
- Product: one **3D animated story** per day ("In this town…", hero Otto), English narration, ≥ 90 s, currently **Christmas horror**.

## STYLE (Arthur 29/11 — applies to ALL accounts)
- The approved visual style is now **[[STYLE_C2]]** (low-poly faceted characters, night city sets, holo panels, slam title intro, word-by-word captions). Read STYLE_C2.md + the images in `style_c2/` and reuse the code in `eps/c2_ep01_youtube/`. Each account keeps its own concept/story but uses this style. This replaces the older "3D engine Otto" look and the hard rule below about style.

## Long YouTube videos ("What if", 10-12 min) -> read [[whatif/GO]] and nothing else first
That folder wins over this file for the What If project (channel, autonomy, schedule, style).

## Two Claude accounts, one relay (22/12) -> [[relais/PROTOCOLE]]
Town (TikTok) = [[relais/COMPTE_TIKTOK]]. What If (YouTube) + all Town voices = [[relais/COMPTE_YOUTUBE]]. This replaces the old daily reminders in `accounts/`.

## Which account am I? → open your file
- Arthur tells you in the first message which file is yours: [[accounts/compte1]] or [[accounts/compte2]].
- That file has YOUR channels, schedule and series. Never post to another account's channels.

## v5 (05/12) — compte 2: read GROWTH_C2.md right after your account file; it overrides title/hook/length/caption rules.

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
- Keep Claude usage low: short answers. Agents: only OURS (motion & objects QC, see OURS.md, compte 2 mandatory since 01/12).
- After any change to the method, update these files and `git push` (Obsidian on Arthur's phone: sync was found broken on 22/12, last copy 28/11; do not rely on it).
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


## STYLE RULE (Arthur, 29/11 night) — overrides older style notes (GUIDE.md "AI cartoon images" etc.)
Every episode of every account uses the low-poly night style: read `STYLE_C2.md` and look at all images in `style_c2/` first. Compte 1 ("In this town"): copy `eps/ep12_c2/` (cshots.py, town.py; person.py has beanie/scarf/coat details). Arthur's extra rules for compte 1: a SMALL SNOWY VILLAGE (never a city or an apartment building), cottages with a village view, Christmas HORROR mood (dark, moon, bare trees, flickering lights, dutch-angle camera), characters must feel alive (head turns, eyes, brows, gestures) and detailed (scarf, buttons, mittens, boots), one cut about every 1.7 s, title announced by Ed ("IN THIS TOWN?!"). Arthur approves nothing in advance: after 29/11 he said "poste pour 4h" for ep12; for later episodes follow accounts/compte1.md.
