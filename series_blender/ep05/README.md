# ep05 My Dad Came Back : moteur rapide, version 2 (23/12/2026)
Remet tout à plat dans un dossier (`cast/*` à côté des `.js`, `s5/` à part), three 0.170 dans `node_modules`, puis `node drive.js peek 0,1,2` et `node drive.js r 0 3297`.
- `fast5.js` : jour et nuit cuits dans le même décor (`mood(0..1)`), galaxie, neige, foule, lampes. `cast.js` : personnages, poses, `reach()` (la main va au point voulu), confettis, éclats, casques. `beast5.js` : la créature, ses mains, le sourire qui fait le tour. `shots.js` : 95 plans.
- `bake5.py` : décor (ville, ponton, maison, scène), 50 min pour jour + nuit. Les nuages ne sont pas cuits (gain énorme). `chars5.py` : habitants, père, vaisseau.
- `tl.py` : silences ajoutés dans la voix. `snd5.py` : son complet. `snr.py` : chaque phrase au moins 5 dB au-dessus du reste. `post.py` : sous-titres équilibrés.
- Pièges : un halo (`glow`) placé au milieu d'un visage le coupe en deux, le mettre devant ; `reach()` seulement après `put()` ; les coupures du serveur arrêtent le rendu, relancer (il reprend tout seul).
- Durée : 3 297 images en 3 h 30 avec 2 processus.
