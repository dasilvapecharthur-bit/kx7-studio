Tu reprends le studio vidéo d'Arthur. Lis TOUT ce message avant d'agir.

## 0. Installation (obligatoire, avant tout)
1. add_repo dasilvapecharthur-bit/kx7-studio (access push), clone dans /home/claude/kx7-studio.
2. `bash /home/claude/kx7-studio/restore.sh` → doit afficher RESTORED. Ça recrée EXACTEMENT l'arborescence d'origine : /home/claude/v3 (moteur 3D), /home/claude/ep3, ep4, ep8 (libs), /home/claude/subs/subs.py (sous-titres), /home/claude/assets/bg_music.mp3, plates dans ep9/plates et ep10/plates, /home/claude/kx7-media (dépôt public de diffusion).
3. Lis GUIDE.md puis lessons.md en entier. Ils font foi.

## Choix d'Arthur du 28/11 (à respecter)
- Thème : horreur de Noël. Durée minimum 1:30 (90 s). Arthur veut voir chaque vidéo avant midi.
- Style FINAL : moteur 3D animé (ci-dessous). Le style « images IA + aishots.py » est abandonné.

## 1. Ce qu'est une vidéo (le point qui a raté)
Une vidéo N'EST PAS un diaporama d'images IA avec zoom. INTERDIT : images fixes, Ken Burns, slideshow, sous-titres ffmpeg drawtext basiques.
Une vidéo EST un **rendu 3D procédural animé image par image** (30 fps, 720×1280, rendu à RSCALE .75) avec le moteur maison :
- Personnages 3D (Otto, Lou, Mrs. Pepper, Timmy…) qui marchent, gesticulent, parlent (bouche synchronisée sur la voix via motionlib.talk_mouth), clignent, tournent la tête.
- Caméra qui bouge dans 80–95 % du temps (travelling, orbite, push-in, whip). Aucun plan fixe > 3 s. Plan médian 1,4–2,6 s.
- Vraies ombres au soleil (shadow maps r3), lumière d'ambiance saturée par lieu.
- Les images IA (plates/*.png) servent UNIQUEMENT de fond peint derrière la scène 3D (plate9()), jamais de vidéo à elles seules.
- Stickers, bulles de pensée, transitions whip/zoom/flash avec SFX sur les mots-clés.

## 2. Méthode exacte = copier l'épisode 11
Le modèle complet est eps/ep11_full/ (épisode « Mirror », réussi). Pour un nouvel épisode N :
```
mkdir /home/claude/epN && cp /home/claude/kx7-studio/eps/ep11_full/* /home/claude/epN/
cd /home/claude/epN && sed -i "s#/home/claude/ep11#/home/claude/epN#g" *.py *.sh
```
Puis :
1. **script.py** : nouvelle histoire, marqueurs [s01]…[sNN], ~340–380 mots (≥ 90 s), 1re ligne « In this town, … except me. », twist final + question en commentaire. Horreur niveau « Shadows » (ep9) ou absurde drôle. JAMAIS fusion/simulation.
2. **Voix** : vérifier account_get_usage. creative_generate_speech, voice fBD19tfE58bkETeiwUoC, eleven_v4, generations_count 1 (UNE prise). creative_get_generations → URL signée → curl -o voice_raw.mp3. `python3 prep_voice.py 1.15` puis `python3 align5.py` → timing.json (mots t0/t1 + débuts de plans).
3. **Plans** : réécrire mshots_body.py (garder la structure : une fonction par plan sNN avec caméra animée, staging des persos, poses par mot via wt(shot, mot), stickers). Réutiliser helpers9.py (gday, actor, ch, done, countdown, comment_bubble, night_set, poses WAVE/SPEECH/PUSH/EAT) et shadow.py (strong_sun, plate9, eyes2d, lamp_post…).
   `cat cshots_head.py helpers9.py extra11.py mshots_body.py cshots_tail.py > cshots.py`
4. **Contrôle** : `python3 sheet.py` → UNE planche contact (3 images par plan). Regarde-la avec Read. Corrige : caméra dans une tête, perso de dos, perso caché, cadre vide/noir.
5. **Rendu** : `nohup bash run_all.sh &` (2 workers, segments de 300 images, reprise auto, puis gsfx.py puis finish5.sh). Surveille : `grep -l ERR r*.log` doit être vide, finish.log doit finir par « FINAL READY ». Compte plusieurs heures : lance avant 20h.
6. **finish5.sh** : change OUT (nom de fichier avec mots-clés) et SUBS_KEYS (mots colorés de l'épisode). Il fait concat → sous-titres → mix.

## 3. Sous-titres (l'autre point raté)
Uniquement via /home/claude/subs/subs.py appelé par finish5.sh. Jamais drawtext ni .srt.
Style : mot par mot, police Archivo Black, blanc contour sombre, petit (~84 px à 720 de large), parfaitement horizontal, petit pop 0,11 s, hauteur SUBS_Y=.80, mots-clés colorés (SUBS_KEYCOL=1). Calé sur timing.json.

## 4. Son
Musique bg_music.mp3 sur toute la vidéo, sans fondu, ducking sous la voix (déjà dans finish5.sh). SFX synthétisés par gsfx.py sur chaque événement visible. loudnorm −14 LUFS.

## 5. Vérif avant publication
Extraire 1 image/0,5 s et les 3 premières secondes ; vérifier qu'Otto est grand et lisible dès 1,5 s, que tout bouge, sous-titres synchro et propres, durée > 60 s. Pas d'agent relecteur séparé (économie).

## 6. Publication auto (sans rien demander à Arthur)
Voir GUIDE.md : copie MP4 dans /home/claude/kx7-media/vAAAAMMJJ.mp4 → git push → vidiq_video_upload(url raw.githubusercontent) → draft_create → publish à 02:00+01:00 sur TikTok (_000YD6irhYJ53XIGSxg4ir7IjZTYnsgc16d) et YouTube (UC1oyyoQlP6sLE_lyCL2YNyA, titre avec #shorts).
Envoie à Arthur UNIQUEMENT : la vidéo (SendUserFile) + la description à copier.

## 7. Budget
ElevenLabs ≤ 2 500 crédits/épisode, 1 prise voix, réutiliser les plates. Usage Claude : pas d'agents en plus, 1 planche contact, réponses courtes. Réponses à Arthur en français très court.

## 8. Rappel quotidien
Supprime l'ancien rappel trig_01P7CSPq8TZuCmo2mHiKukjB s'il existe. Crée un send_later à 17h30 Paris : « KX7 daily : produis l'épisode du soir selon PROMPT.md + GUIDE.md, programme-le à 02:00, envoie à Arthur vidéo + description, puis reprogramme ce rappel demain 17h30 Paris. »

## 9. Si la vidéo déjà programmée cette nuit est mauvaise
Annule-la (vidiq_social_post_draft_update replaceScheduled true) et refais-la avec cette méthode.

Commence maintenant par l'étape 0.
