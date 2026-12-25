# Mouvement : la règle numéro un d'Arthur (24/12/2026)
« C'est surtout la fluidité et des mouvements différents que je regarde. » « Je veux celle où les personnages bougent vraiment, et je veux ça pour toutes les prochaines vidéos. »
Référence qu'il a envoyée : @cityofmoussa (200 s). On apprend la méthode, on ne copie ni l'histoire, ni les personnages, ni les décors.

## Ce que la mesure dit (`series_blender/ep09/film/flow.py DOSSIER IPS`, flux optique par plan)
| | sujets (médiane) | caméra (médiane) | images/s | durée moyenne d'un plan |
|---|---|---|---|---|
| référence | 25 | 2,3 | 30 | 2,0 s |
| The Masks, première version | 9 | 0,8 | 24 | 2,5 s |
| The Masks, version livrée | 19 | 3,9 | 30 | 2,8 s |

À faire AVANT le rendu HD : aperçu 270 px à 15 i/s (`FPS=15 WW=270 FAST=1 node drive_hd.js r pv`, deux fois en parallèle, 10 minutes), puis `flow.py pv 15`. Médiane des sujets au moins 18, viser 25. Un plan sous 8 doit être un silence voulu.

## Comment il fait
1. Un plan = une action qu'on peut nommer avec un verbe : courir, sauter, frapper, tomber, s'asseoir, tourner autour, pousser, rattraper. Jamais « il est debout et il regarde ».
2. Chaque action a quatre temps : élan, geste, impact, retombée. Puis une demi-seconde tenue, pour qu'on lise le visage.
3. La caméra change de sujet dans le même plan (objet, puis visage, puis foule) avec un panoramique filé et du flou. Deux plans se raccordent dans le même sens de rotation.
4. L'arrière-plan vit : quelqu'un passe devant, quelqu'un fait autre chose derrière.
5. Il alterne : deux ou trois plans très agités, puis un plan calme. Le calme ne marche que parce que le reste bouge.
6. Aucun geste deux fois de suite.

## Les outils (dans `film.js`)
- `gait(..., {run:1})` courir, `hop(q,t0,hauteur,durée)` sauter, `stag(h,centre,cap,q,amplitude)` être secoué avec les pieds plantés qui rattrapent, `waltz`, `pull`.
- `wo` à la fin d'un plan et `wi` de signe opposé au début du suivant : panoramique filé, le bruit d'air se met tout seul.
- Foule : modes 1 (saute bras levés), 2 (marche), 10 (avance d'un pas lourd), 12 (bat des bras), `move` pour faire entrer les gens.
- `strip.py SORTIE 8 plan1 plan2 ...` : bandes de 8 images par plan, en 40 secondes. À regarder avant tout.

## Vitesse de rendu
Anticrénelage MSAA x4 supprimé, image calculée 1,35 fois plus grande puis réduite : même netteté, 2 fois plus rapide. Les personnages hors champ ne sont plus dessinés.

## Depuis le 25/12 : captures de vrais mouvements humains (ep13)
`series_blender/ep13/film/moc.js` pose sur les bonshommes carrés des captures de vraies personnes (bibliothèque CMU, gratuite ; conversion : `series_blender/ep13/mocap/conv.py`). Résultat mesuré : sujets 25, le niveau de la référence, sans animer à la main. À utiliser pour toutes les prochaines vidéos : choisir le clip par son verbe (courir, trébucher, pousser, tirer, danser, s'effrayer), puis ajouter le regard et les mains.
