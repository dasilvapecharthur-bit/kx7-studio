# STUDIO BLENDER (depuis le 26/12/2026)

Remplace le moteur Three.js. Tout est fait dans Blender 5.3 (module `bpy`), rendu Cycles : vraie lumière qui rebondit, ombres douces, flou de profondeur, flou de mouvement. Coût : 0 €. Aucune image ni vidéo générée par IA.
**Statut : scène test. Arthur doit valider avant que ça remplace l'ancien moteur.** Aucune vidéo sans sa demande.

## Règle n°1 : personne ne traverse personne (demande d'Arthur, 26/12)
1. Placer les personnages à la main avec de vraies distances (2,3 unités minimum entre deux adultes).
2. `collide.solve()` : à chaque image, une boîte par partie du corps (15 par personnage). Les corps s'écartent, les mains sont déviées, le tout lissé dans le temps.
3. Un contact voulu (main sur une épaule) se déclare avec `touch=` et se place à la main.
4. `python3 scene.py check 2` : contrôle triangle contre triangle sur les vrais maillages. **Il doit afficher 0, sinon pas de rendu final.**
5. Regarder aussi la ligne `move` : une main qui dépasse 0,6 par image saute à l'écran. Il faut alors replacer les personnages.
6. Les objets lancés (chapeaux) prennent une trajectoire qui ne touche ni tête ni autre objet.
7. Ne jamais cacher un contact avec la caméra.
Limite : le contrôle porte sur personnage contre personnage. Le bras d'un personnage contre son propre corps est géré par des boîtes (approché), et les vêtements longs peuvent se faire traverser par la jambe : réduire la foulée.

## Bibliothèques
| Fichier | Contenu |
|---|---|
| `tex.py` | 12 matières (tricot, tissage, cuir, pierre, pavés, bois, tuile...), calculées, libres |
| `blox.py` | fabrique de personnages carrés : cheveux, chapeaux, écharpes, manteaux |
| `cast.py` | 12 habitants différents |
| `face.py` | visages dessinés : yeux, sourcils, larmes, bouche selon les sons |
| `act.py` | mouvements humains CMU, regards, mains guidées, lecture des lèvres |
| `collide.py` | séparation et contrôle |
| `town.py` | décor, soleil, ciel, lampes, caméras |
| `scene.py` | la scène : `peek` (images), `check` (contrôle), `anim` (rendu qui reprend où il s'est arrêté) |
| `mix.py`, `post.py` | son avec les voix déjà enregistrées, finition, sous-titres |

Lancer `python3 tex.py` une fois. Il faut `~/mocap/clips` (voir series_blender).

## Ordre de travail
Histoire et voix existantes > placement > `peek` > `check` à 0 > aperçu animé petit format > rendu > son > contrôle image par image > une amélioration notée ici.

## Pièges trouvés
- Texture du visage changée à chaque image : il faut `update_tag()` sur l'image ET le matériau, sinon Cycles affiche l'ancien visage.
- Flou de mouvement : obturateur en position START et dernière clé de chaque plan en CONSTANT, sinon la dernière image bave sur le plan suivant.
- Une main guidée vers un point du monde doit retirer le décalage du sol (personnage à genoux).

## Scène test livrée le 26/12/2026 (13,6 s, 408 images)
- Rendu 720 x 1280 agrandi en 1080 x 1920, 6 échantillons, flou de mouvement. Contrôle des maillages : 0 traversée sur 204 images.
- Temps mesuré : environ 2,4 images par minute sur 2 coeurs, sans carte graphique. Un film de 2:20 (4200 images) = environ 29 h : impossible tous les jours ainsi.
- Pistes : 540 x 960 et 5 échantillons (environ 8 à 10 h par film, estimation), ou une carte graphique (ordinateur d'Arthur, à tester).
- `skirt=` dans `act.pose` garde les jambes dans les manteaux longs (défaut vu sur la petite fille, plan refait).
- Reste à améliorer : le visage du garçon est un peu orange en gros plan, les chapeaux volent hors champ au milieu du dernier plan, le sol a des ombres de fanions pixelisées.
- Amélioration suivante : mains ouvertes et doigts qui bougent.

## Calcul à plusieurs conversations (demande d'Arthur, 26/12)
- La partie 1 (conversation principale) crée et contrôle TOUT le film, règle `travail.json` (nom, etat PRET, scène, taille, échantillons, découpe en 6), dépose le fichier `sol_*.npz` et 2 images de référence dans `etalons/NOM_0000.png`, pousse sur main.
- Arthur colle la même phrase dans 5 conversations, avec le numéro 2 à 6. Elles lisent `PARTIE.md`.
- La partie 1 fait `python3 part.py 1`, puis `python3 rassemble.py DOSSIER`, `mix.py`, `post.py`, contrôle et livre. Une partie manquante se rattrape ici avec `python3 part.py K`.
- Ne plus toucher à scene.py, act.py, collide.py, cast.py une fois l'état PRET.
- Après livraison : etat FINI, les branches `video/NOM/partie-*` restent (environ 100 Ko par image). Ne pas les effacer ni les réécrire : seul Arthur peut le faire sur GitHub s'il le veut.
- Découper selon le temps de calcul des plans, pas seulement le nombre d'images. Un calcul seul : 15 à 24 s par image en 720 x 1280.
