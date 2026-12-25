# ep13 « Four Knocks » (25/12/2026)
Film de 2:03, 62 plans, 1080x1920, 30 i/s. Une ville entière construite sous une vague géante gelée (environ 130 maisons à visage en terrasses, d'autres suspendues à la glace), une maison vivante qui se lève et s'en va, une créature aux membres immenses, 16 habitants tous différents.
Voix et bruits : déjà enregistrés (voir `relais/VOIX_DEJA_FAITES.md`). Aucun crédit dépensé.

## Nouveau : de vrais mouvements humains
Les corps ne sont plus animés à la main : ce sont des captures de vraies personnes (bibliothèque CMU, gratuite, dépôt GitHub `una-dinosauria/cmu-mocap`), converties par `mocap/conv.py` et posées sur les bonshommes carrés par `film/moc.js`.
- `play([[clip,debut,duree,{v:vitesse,m:miroir}]],{at,yaw,sc,go,path})` rejoue un clip ; `M(image,{look,L,R,lean,dz,sqa})` y ajoute regard, mains, sauts.
- Yaw 0 = vers -y, PI = vers +y.
- Clips extraits : 01_09 01_10 02_04 02_06 09_01 13_04 13_10 13_14 13_26 13_33 13_39 14_30 15_06 16_01 16_03 16_08 18_05 19_05 22_02 22_03 22_04 22_12 23_02 23_03 23_12 28_11 28_13 28_14 28_15 28_19 49_02 54_03 54_10 54_12 54_16 55_12 55_28 56_02 56_08 69_39 74_01 75_20 76_11 77_01 77_05 77_09 77_29 79_02 79_45 79_47 79_48 79_54 79_56 79_63 79_68 79_69 79_70 79_71 79_72 79_73 79_88 79_95 80_29 80_30 81_05 81_06 81_07 81_08 81_14 82_02 82_05 82_06 82_10 85_07 85_10 88_02 90_16 90_17 90_18 90_28 91_18 91_25 91_32 91_59 104_03 104_13 104_41 104_53 111_03 111_21 111_36 111_37 113_13 113_15 118_01 120_05 120_08 120_22 127_05 127_19 127_23 127_25 132_42 133_01 134_01 136_17 137_08 137_12 139_09 139_10 139_29 141_16 142_16 142_20 143_04 143_18 143_34 143_37 143_41
- Pour refaire les clips : cloner le dépôt, puis `conv.py`.

## Fabrication
1. `bl/cast13.py` (personnages), `bl/wave13.py 24 SORTIE` (ville, 5 min), `bl/room13.py` (intérieur dont les côtes respirent). Ils demandent `folk9.py` (ep07), `kit.py`, `bell8.py`.
2. `film/act1.js` à `act4.js` : les plans. `world13.js` : maison vivante (`House`), créature (`Knock`), accessoires.
3. `strip.py` (bandes de 6 images par plan), aperçu 270 px complet, `flow.py` : sujets 25, caméra 4 (référence d'Arthur : 25 et 2,3).
4. `dump13.sh 1,2,3,4`, `mkwords.py`, `snd13.py` (une fois sans argument, deux fois avec `1`).
5. Dossier figé, `N=1,2,3,4 node drive30.js r fr` deux fois (environ 50 images par minute), `post.py` en deux morceaux.

Gags qui reviennent : le voisin à la casserole frappe un quatrième coup sur le ventre du père ; la grand-mère dort quoi qu'il arrive ; panneau « FOR RENT, warm floors » ; la maison rote une pantoufle.

Livré le 25/12 à 13 h 30 (demandé avant 15 h). Rendu HD : 3682 images en 1 h 20.

## Ce que la relecture en grand a rattrapé (à vérifier d'office la prochaine fois)
- Bras ou manteau de la créature qui traverse le mur : reculer le corps, ralentir la descente, pousser le tissu avec `wind`.
- Têtes à travers la table ou l'armoire : `dz` négatif, corps plus loin.
- Meuble qui bouche l'image une seule fois : caméra trop près d'un meuble. `den.py` (une image sur 9 de tout le film) et `gl.py` (éclairs, images figées) le montrent.
- Plan vide (juste un tapis) : remettre un visage et une main dedans.
- Doigts pliés : attention aux gestes grossiers involontaires.
- Post : `pop()` éclaircit un peu et ravive les couleurs, la référence est plus claire que nous (91 contre 75 en moyenne).
- Son : la musique remonte dès que la voix fait une pause, même dans une phrase.
