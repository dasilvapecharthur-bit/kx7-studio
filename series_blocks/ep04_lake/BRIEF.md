# TOWN ep04 : THE LAKE

Vertical, TikTok VeryBounce, série « In This Town ». **Horreur, sans aucune blague.** Idée d'Arthur : un monstre dans un lac façon Loch Ness, le héros le voit, personne ne le croit.
La voix vient de `relais/town/2026-12-23-lake/`, la vidéo est faite par le compte TIKTOK. Pas de date limite : pas un sujet de Noël. (Krampus et chat de Noël : refusés par Arthur.)

## Pitch
Un garçon voit quelque chose d'immense emporter son meilleur ami dans le lac, mais personne ne le croit, parce que personne ne se souvient que cet ami a existé. Il y retourne la nuit pour filmer la preuve, et quand il rentre chez lui, c'est sa propre mère qui ne sait plus qui il est.

## Ce qui doit faire peur
- **On comprend trop tard.** Le monstre n'est pas le pire : c'est d'être effacé.
- **On ne le voit jamais en entier avant 0:55.** D'abord un remous, puis une ombre plus longue que le ponton, puis des yeux.
- Indices que le spectateur peut repérer au deuxième visionnage : chaises vides en classe, boîtes aux lettres sans nom, **la marque noire à la cheville du héros** visible dès l'école, et des photos de famille où il commence déjà à pâlir.
- Aucun cri du monstre. Il est calme. C'est pire.
- Aucune blague, aucune grimace, aucun rebond comique.

## Les 2 premières secondes
- **Image 0** : vue de très haut, un lac gris-vert immense, une minuscule barque au centre. Sous la barque, une ombre **dix fois plus longue** commence à bouger. Image claire et lisible, brume pâle, pas une nuit noire.
- 0,8 s : au ras de l'eau, deux garçons de dos au bout d'un vieux ponton. L'eau devient plate comme une vitre.
- 1,6 s : un seul garçon.
- Texte dès l'image 0 : `NOBODY EVER DROWNED HERE`. Voix à 0,0 s.

## Personnages (tous nouveaux)
- **Le héros**, 12 ans : ciré jaune, cheveux bruns mouillés, marque noire à la cheville. **On n'apprend jamais son nom** : la vidéo coupe dessus, et c'est ce que les gens vont commenter.
- **Theo**, 12 ans : bonnet rouge vif. Le bonnet reste flottant sur l'eau après sa disparition, puis coule tout seul.
- La mère de Theo, le shérif, la maîtresse, la mère du héros (douce, polie, vide).
- **Le monstre** : dessin original, organique, jamais en blocs. Cou interminable couvert d'algues et de vieilles cordes d'amarrage, peau pâle et translucide, **rangées d'yeux laiteux qui s'ouvrent l'un après l'autre**. Au fond de sa gorge, très loin, on devine des silhouettes debout, dont un bonnet rouge.

## Décors
Lac gigantesque entre des montagnes, ville étagée sur la rive avec trop de maisons vides ; ponton ; chambre de Theo devenue un placard ; immense école presque vide, rangées de tables à perte de vue (plan « waouh » n° 1) ; milieu du lac à 3 h, barque minuscule face au cou qui monte sans fin dans la brume (plan « waouh » n° 2) ; porte de la maison.

## Différences à garder avec « Mary »
Pas de reflet, pas de miroir, pas de main qui sort de l'eau, pas de monstre qui court dans la ville. Ici : brume, gris-vert, silence, lenteur.

## Lumière par acte
Matin de brume pâle → intérieurs beiges trop propres → école froide → nuit bleu-vert avec la seule lampe torche → aube normale et rassurante pour le pire moment.

## Son
Musique de base de la série, forte mais étouffée. Eau, bois qui craque, cloche de bouée au loin. **Coupure totale** quand l'eau devient plate, les deux fois : c'est le signal que le spectateur apprend à craindre. Voix de Theo lointaine et noyée. Dernière phrase : plus aucune musique.

## Fin
Gros plan sur la mère, sourire poli. Le héros regarde ses mains : elles deviennent transparentes. Il se tourne vers **la caméra**. La voix se coupe net sur « My name is… ». Image 0 : la barque, vide. Boucle.

## Méthode
Partir de `ep02_mary/` (eau, brume, monstre organique) et `ep03_mummy/` (décors géants, `TnAt`, lumière par plan). Lire `../README.md`, contrôler avec `OURS.md`. 1080×1920, 24 i/s, la voix fixe la durée.

## Description
> In this town, nobody ever drowned in the lake… that's what they tell you 🌫️ Do you remember his name? #inthistown #scarystories #lakemonster #horror #animation

## Etat au 22/12, 17h50
Decors, creature, 65 plans, textures detaillees (detail.js), sous-titres et son sont faits dans ce dossier. NE PAS REFAIRE. Il manque la voix.
Quand `relais/town/2026-12-23-lake/voix.mp3` + `mots.json` existent : etat.json = EN_PRODUCTION, `npm i`,
`python3 tight.py`, `./pk.sh "t1,t2"` pour relire les plans, `node drive.js r 0 N/2` et `r N/2 N` (2 processus max),
`python3 audio.py`, `post.py`, montage final, envoi a Arthur. Il poste lui-meme.
Si etat.json est deja EN_PRODUCTION ou LIVREE : une autre conversation s'en occupe, s'arreter.
