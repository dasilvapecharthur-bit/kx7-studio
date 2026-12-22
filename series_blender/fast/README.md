# Moteur rapide (22/12/2026)
Lumière calculée une fois dans Blender (`kit/bake.py`, ~20 min par décor, couleurs par sommet), puis film en Three.js : ~3 à 4 s par image en 1080x1920 avec 2 processus, contre 7 min dans Blender.
- `fast.js` : décor, acteur (`Actor`, `act()` = poses clés avec anticipation et dépassement), nuages, flou de fond, flou de mouvement de caméra, couleurs AgX. Coordonnées Blender partout.
- `kit/exph.py astro` : exporte un personnage et ses visages. Héros de The Last Dragon : **l'astronaute** (choix d'Arthur, 22/12 23h35).
- Pour lancer : remettre `set/*` et `astro/*` à côté de `fast.js`, installer three 0.170, `node drive.js peek 0,1,2`.
- Pièges : métal cuit noir si Metallic=1 ; enlever les nuages du décor cuit ; pas plus de 2 M de sommets ; ne pas lancer deux Blender à la fois (mémoire).
