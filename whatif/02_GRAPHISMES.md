# 02 : Graphismes et 3D

## Le moteur : `kit/`
Three.js, **horizontal 1920×1080, 24 images/s**, sans carte graphique. Il tourne et a été testé le 22/12.

```
cd whatif/kit && npm i && npm i --no-save @fontsource/barlow-semi-condensed && python3 setup.py
node drive.js demo.js peek 0,5,9        # images de contrôle dans pk/
node drive.js demo.js r 0 288 fr        # rendu ; relancer reprend où ça s'est arrêté
```
Vitesse mesurée : ~0,6 à 1 s par image, jusqu'à ~2 s sur les reliefs régionaux. Avec 2 processus, compter **2 à 4 h pour 11 minutes**.

`demo.js` = les 24 premières secondes de l'épisode 1. **C'est le modèle à copier** : un `shot(début, () => (t,k) => {...})` par plan. `t` = secondes dans le plan, `k` = avancement de 0 à 1.

### Trois scènes prêtes
| Scène | Ce qu'elle fait | Réglages utiles |
|---|---|---|
| `Globe()` | La Terre avec vrai relief et vrais fonds marins, mer qui monte ou descend au mètre près | `lat, lon, d` (distance), `spin` (1 = normal, 0 = arrêtée), `rise` (mètres de mer en plus ou en moins), `mark` (rouge = terre perdue, sable = fond découvert), `ox` (décale le globe pour laisser la place au texte), `sun`, `night` |
| `Relief(lat0,lat1,lon0,lon1)` | Une région en maquette 3D, relief exagéré | `ex` (exagération), `c` et `t` (caméra), `spin`, `rise` |
| `City()` | Une ville immense au coucher du soleil, qui peut être engloutie | `level` (mètres d'eau) ; la caméra passe sous l'eau toute seule |

`globe.at(lat,lon)` donne la position à l'écran d'une ville, pour y accrocher une étiquette.

### Habillage
`big` (mot qui claque) · `plate` (cartouche jaune) · `tag` (étiquette de ville avec trait et point qui pulse) · `text` · `depthBar` (jauge de profondeur) · `cap` (sous-titre) · `flash` · `show(..., {shake, bloom, vig})`.

### Les données (vraies, libres de droits)
- `elev.png` : altitude et profondeur du monde entier. Fonds marins Natural Earth (domaine public), relief terrestre dérivé de l'image topographique NASA fournie par `three-globe`. Précision : ~14 km par point, les sommets isolés sont rabotés. **Pour l'altitude exacte d'une ville, prendre une source, pas la carte.**
- `sea.json` : niveau de la mer quand la Terre ralentit. Volume d'eau constant, renflement retiré.
- `earth-blue-marble.jpg` : NASA, domaine public.

## À construire au fil des épisodes
Chaque épisode ajoute **au moins une grande scène nouvelle** au moteur, réutilisable ensuite :
1. Coupe de la Terre (croûte, manteau, noyau qui brille).
2. Vague géante face à une côte, au ras de l'eau.
3. Lune et orbite, avec la bonne échelle quand on le dit.
4. Impact : traînée, flash, onde de choc qui fait le tour du globe.
5. Forêt, désert, glace, au niveau du sol.
6. Foule et petits personnages, seulement en silhouette. Le style en blocs de Town reste à Town.
7. Volcan, ciel de cendres, éclairs.
8. Ville vue de la rue, voitures, vitres qui explosent.

Outils possibles : Three.js (base), shaders maison pour eau, feu, nuages et fumée, Blender pour **une** scène clé courte (très lent ici), ElevenLabs pour une image de fond si les crédits le permettent. Pas d'image fixe avec zoom : Arthur déteste.

## Couleurs
| Rôle | Code |
|---|---|
| Fond nuit | `#070B14` |
| Texte | `#F4F1E8` |
| Accent, chiffres, « IF » | `#FFC91F` |
| Danger, terre perdue | `#FF3B30` |
| Mer | `#1FB6D9` |

Une couleur = un sens, dans toute la chaîne. Jamais plus d'un accent jaune fort par plan.

## Textes à l'écran
- Titres et chiffres : **Anton**. Le reste : **Barlow Semi Condensed**.
- **Une idée par écran**, 1 à 4 mots. Chiffre minimum 110 px, étiquette minimum 40 px : tout doit se lire sur un téléphone.
- Un chiffre qui compte toujours vers sa valeur finale, au moment exact où la voix le dit.
- Unités : mètres et kilomètres à la voix, pieds et miles en petit à l'écran quand c'est un chiffre clé (public américain).
- Pas de sous-titres mot à mot en continu. Utiliser les sous-titres YouTube (fichier .srt à envoyer).

## Caméra et montage
- La caméra bouge toujours, même très lentement.
- Changer d'**échelle** sans arrêt : espace → pays → rue → objet → espace. C'est ce qui donne le vertige.
- Un plan : 3 à 6 s en moyenne, 1,5 à 3 s dans les accélérations, jusqu'à 10 s pour LE grand plan de l'acte.
- Jamais deux plans de globe de suite avec le même angle. Jamais plus de 20 s sans une scène au niveau du sol.
- Transitions : coupe sur un mouvement, plongée à travers les nuages ou l'eau, éclair blanc court sur un impact. Pas de volets ni d'effets gratuits.
- **Un plan « waouh » par acte**, annoncé par un silence.
- Une ambiance de lumière par acte : bleu nuit → orange → rouge → blanc dur → aube.

## Erreurs déjà vues, à ne pas refaire
- Scène sous l'eau trop sombre : garder une surface claire en haut du cadre.
- Étiquette qui sort du cadre, texte collé au bord (garder 90 px).
- Voile blanc-bleu sur le bord éclairé du globe : ne pas monter l'atmosphère.
- Deux chiffres importants en même temps.
- Un `flash` mal borné peut laisser l'écran blanc plusieurs secondes : toujours regarder une image par seconde du rendu final.
- Une image noire peut cacher une erreur : lire les messages `ERR`.

## Règles
Pas de personne réelle, pas de logo, pas d'image d'actualité, pas de vraie catastrophe filmée. Pas d'images de victimes. Tout doit se voir comme une simulation.
