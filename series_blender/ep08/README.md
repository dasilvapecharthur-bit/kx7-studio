# ep08 « The Bell » (24/12/2026)
Film de 2:46, 53 plans, 1080x1920, 24 i/s. Bonshommes carrés, rendu Three.js + lumière cuite dans Blender.

Ordre de fabrication :
1. `bl/folk10.py`, `bl/titan8.py`, `bl/bell8.py` : personnages, géant, ville et clocher (Blender, cuisson des lumières). Demandent `kit.py` et `folk9.py` (ep07).
2. `film/mk.py` : fabrique `eng.js` à partir du moteur de l'ep07 (`fast7.js`).
3. `film/act1.js` à `act4.js` : les plans. `hero.js` : corps et ressorts. `face.js` : visages redessinés à chaque image. `film.js` : montage, lèvres, lumières.
4. **Avant tout rendu HD : `film/audit/`.** `audit.js` mesure chaque articulation sur tout le film en 1 minute, `an.py` signale les sauts, les personnages figés, les bras jumeaux et les visages cachés, `touch.py` vérifie que les mains touchent vraiment. Corriger, recommencer, puis aperçu en 360 px, puis HD.
5. `drive_hd.js r fr` lancé deux fois : chaque processus prend les plans libres. Environ 2 h 30.
6. `dump.js`, `mkwords.py`, `snd8.py` (4 passages) : son. `post.py` : netteté, sous-titres, encodage.

Ce qui a rendu l'animation fluide : dans `hero.js`, `iz()` absorbe tout saut de pose (racine, mains, pieds) avec un ressort qui part à vitesse nulle, et `foot_()` transforme un appui déplacé en vrai pas.
