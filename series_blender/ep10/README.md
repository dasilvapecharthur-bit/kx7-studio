# ep10 « The Black Letter » (25/12/2026)
Film de 2:20, 71 plans, 1080x1920, 30 i/s. Un port pris dans la glace : les maisons sont des bateaux dressés, la proue vers le ciel. Phare-horloge, lampions, 11 personnages joués et 14 têtes de foule, tous nouveaux, visages nus.
Voix et bruits : enregistrés avant (`relais/VOIX_DEJA_FAITES.md`). Aucun crédit dépensé.

## Refaire ou s'en servir pour la suite
1. `pip install bpy pocketsphinx brotli`, copier tous les `bl/*.py` d'ep05 à ep10 et `kit/*.py` dans `/home/claude/bl`, les `film/*` d'ep09 puis d'ep10 dans un dossier de travail, `npm i three @fontsource/lilita-one @fontsource/patrick-hand`.
2. `bl/cast10.py` : personnages (7 s chacun). `bl/hull10.py 34 SORTIE` : la ville (8 min). Aperçu en 2 min avec `2` au lieu de `34`.
3. `film/mk.py` fabrique `eng.js`, `kit10.js`, `world10.js`, `hero.js`, `face.js` à partir de l'ep09. `props10.js` : lettres, feuille écrite, pain, ballon, chaîne, banc.
4. `align.py` : minutage de chaque mot sans ElevenLabs. `lines.py` : découpe des phrases.
5. `st.sh SORTIE N plan1 plan2...` : bandes d'images, à regarder avant tout. Aperçu complet 270 px : 25 min.
6. `drive_hd.js r fr` deux fois. `snd10.py` puis deux fois `snd10.py 1`. `post.py`.

## Appris ce jour-là
- `dayL()` : vrai jour d'hiver avec la même cuisson de nuit (`U.dy`), aube avec `dawn:1`.
- `free()` dans `film.js` écarte maintenant aussi la foule qui touche la caméra (elle bouchait l'image pendant 3 images).
- Un géant qui se penche jusqu'au sol : `px` + `sx` + `hz` ensemble (plan `hat`).
- Un visage caché marche très bien : deux lumières, qui pleurent de la lumière (`dark` dans `face.js`).
- Lettres et mots lisibles à l'écran : classe `Sheet`.
