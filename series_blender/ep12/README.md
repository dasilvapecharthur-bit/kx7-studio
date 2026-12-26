# ep12 « The Hook » (26/12/2026)
Film de 2:20, 64 plans, 1080x1920, 30 i/s. Une ville au fond d'une mer, bâtie dans des objets géants perdus (livres, lanternes, tasses, bouteilles) ; des hameçons cachés dans de belles choses ; un enfant géant et son grand-père dans une barque.
Voix et bruits : déjà enregistrés (voir `relais/VOIX_DEJA_FAITES.md`). Aucun crédit dépensé.

## Fabrication
1. `bl/cast12.py` (Wren, June, Sol, grand-père, voisins) et `bl/lost12.py` (ville, barque, leurres). Demandent `folk9.py`, `kit.py`. Ville finale : 34 échantillons.
2. `film/act1.js` à `act4.js` : les plans. `world12.js` : décor, `mk12.py` génère `eng.js`. Clips humains : `ep13/mocap`, liste dans `clips.txt`.
3. `bash st.sh SORTIE.jpg 6 plan1 plan2` : bandes d'images par plan. Puis aperçu 270 px complet.
4. `lines.py` (découpe des voix), `mkwords.py`, `snd12.py` (une seule musique, -14,8 LUFS).
5. Dossier figé, `N=1,2,3,4 node drive30.js r fr` deux fois (40 à 50 images par minute), `post.py` en deux morceaux.

## Pièges rencontrés
- Le code `ro` choisit la matière : .26 = métal doré, .5 = bois, .42 = cuir, .45 = peau. Ne pas les employer pour autre chose.
- Épaisseur des fils : utiliser `K.eye.p`, sinon elle dépend du plan précédent.
- Géant qui tient un enfant : entre pouce et index (`pinch()`), sinon les doigts traversent le corps.
- `turn:` tourne la ville à chaque plan pour varier les fonds.
- Flou de mouvement `mb` à .2 au plus quand la caméra suit le héros.
- Mouvement mesuré sur l'aperçu : sujets 13,9 (médiane), sous l'objectif de 18. Les gestes ont été renforcés ensuite, sans nouvelle mesure. À viser plus haut la prochaine fois.
