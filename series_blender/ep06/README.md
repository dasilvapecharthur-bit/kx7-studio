# ep06 The Hole (23/12/2026) : la grande ville
Même méthode que `ep05` (moteur Three + décor cuit dans Blender). Nouveautés :
- `bl/city6.py` : la ville en modules. Une place unique + le puits + la caverne, puis 8 blocs, leurs versions légères et 3 rues, répétés par `fast6.js` (`TL`, 137 cases + 10 îles). `CITY.h(case)` donne la hauteur : la ville peut pousser en direct. Cuisson finale : 40 min (36 échantillons).
- `cast.js` : personnages, copies « parfaites » (hue 4), foules (`CH_` détaillée 420, `CL_` 5 200), objets en nombre (`CHA` chaises, `TRF` voitures, `TRE` arbres, `BXS` maisons).
- `shots.js` : 119 plans. `WH` = transitions filées (h/j = côté, u = vers le haut). `COR`/`cut()` = personne ne se place devant l'objectif. Les rues passent à x ou y = ±30, pas au milieu des façades.
- `bl/fx7.py` : visages `wide` (bouche ronde) et `scream` (peur) : `shout` a l'air content, ne pas s'en servir pour la peur.
- Bras levés : un écart positif les croise devant le visage, `fixA` corrige.
- `snd6.py`, `snr.py x` puis `snr.py d` : chaque phrase au moins 5 dB au-dessus du reste.
