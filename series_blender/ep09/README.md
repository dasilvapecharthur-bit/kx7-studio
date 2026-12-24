# ep09 « The Masks » (24/12/2026)
Film de 1:56, 42 plans, 1080x1920, 30 i/s. Une ville d'hiver dans la souche d'un arbre géant, 32 personnages masqués tous différents.
Voix et bruits : enregistrés le matin du 24/12 (voir `relais/VOIX_DEJA_FAITES.md`). Aucun crédit dépensé pour ce film.

Fabrication, 1 heure et demie avant le rendu HD :
1. `bl/mask9.py` : personnages (demande `folk9.py` de l'ep07 et `kit.py`). Le masque est une plaque sculptée (`maskon`), le visage du masque est dessiné par `film/mask.js`.
2. `bl/stump9.py 34 SORTIE` : la ville (demande `bell8.py` de l'ep08). Cuit deux lumières : lune seule (`bk`) et lanternes (`bn`), le film passe de l'une à l'autre avec `U.lo` : les lanternes peuvent vaciller ou s'éteindre.
3. `film/film.js` : foule rangée en cercles (`crowd`), valse par couples (`dance`, `waltz`), dégagement automatique entre la caméra et le sujet (`free`), buée (`vap`).
4. Contrôle AVANT HD : `film/audit/`, aperçu 360 px, planches.
5. `drive_hd.js r fr` deux fois. 6. `snd9.py` (une fois sans argument, trois fois avec `1`) puis `post.py`.

Indices cachés, à garder en tête pour la suite : seuls ceux qui respirent font de la buée ; les masques ne clignent jamais avant la révélation ; la tour de l'horloge cligne une fois à la fin.

## Reprise de l'image du 24/12 après-midi (« c'est pas beau des fois »)
Ce qui n'allait pas sur les premières images HD, et ce qui le règle. À appliquer d'office aux prochains films :
- Taches triangulaires dans la lumière : `calm()` dans `stump9.py` lisse le bruit de cuisson entre sommets voisins.
- Matières plates : un code de matière par sommet (attribut `gl`), lu par le shader de `eng.js` : bois veiné, écorce, pierre, neige qui scintille, tissu, métal, vitres.
- Lanternes à facettes et brûlées : retirées de la cuisson, exportées dans `lan.json`, dessinées en direct par `world9.js` (papier plissé, 18 segments).
- Neige en facettes, points noirs : collines lisses, chemin creusé avec traces de pas.
- Bord des masques en dents de scie : plaque `maskon()` et décor qui couvre tout le masque.
- Nuques et crânes nus : cheveux et `nape` sur toutes les têtes, même dans la foule (niveau de détail `xh` pour les visages proches).
- Buée qui bleuit les visages, gros flocons ronds : buée réduite, flocons plus petits.
- Première image : couple entier visible, grand masque et foule derrière, jamais un personnage coupé au bord.
Son : seule musique `assets/bg_music.mp3`, à sa hauteur d'origine, de la première à la dernière image ; elle baisse seulement sur les silences de l'histoire.

Livré le 24/12 à 23 h 18. Rendu HD : 3482 images en 2 h 10 (deux `drive_hd.js`), finition 10 min (`post.py` en deux morceaux, assemblés sans réencodage). Prochaine étape pour égaler la référence : des plans plus courts (2 s) et plus d'actions.
