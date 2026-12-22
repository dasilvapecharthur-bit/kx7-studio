# 07 : Fabriquer la vidéo, sans rien casser

## Préparer
```
bash restore.sh                      # seulement si on réutilise un ancien moteur
cd whatif/kit && npm i && npm i --no-save @fontsource/barlow-semi-condensed && python3 setup.py
```
Travailler dans une copie : `/home/claude/wif/epNN/` (copier `kit/*.js`, `index.html`, `*.ttf`, `elev.*`, `sea.json`, `earth-blue-marble.jpg`, lier `node_modules`).

## Ordre et temps (machine à 2 processeurs)
| Étape | Temps approximatif |
|---|---|
| Recherche, script, vérification | 30 à 60 min |
| Voix (8 actes) + calage des mots | 15 min |
| Écriture des ~140 plans, planches de contrôle | 1 h 30 à 2 h 30 |
| Rendu de ~16 000 images | 2 à 4 h |
| Musique, bruitages, mixage | 30 min |
| Contrôle, corrections, export | 45 min |

**Une vidéo = 6 à 9 h de travail.** Lancer « go » au moins 12 h avant l'heure voulue. Si Arthur donne une heure impossible, le dire tout de suite et proposer la suivante.

## Voix → plans
1. Un fichier audio par acte, assemblés dans `voice.wav`, avec les silences voulus.
2. Transcrire pour avoir l'heure de chaque mot → `words.json`.
3. Dans `shots.js`, caler les coupes **sur les mots** (la fonction `at('mot', n)` à écrire dans l'épisode), jamais à la seconde au hasard.

## Rendu
```
node drive.js shots.js r 0 8000 fr &  node drive.js shots.js r 8000 16000 fr &  wait
```
- **2 processus maximum**, sinon la mémoire sature.
- Le rendu reprend où il s'est arrêté : relancer la même commande suffit.
- Les tâches de fond s'arrêtent quand la conversation se termine : rester actif avec des attentes au premier plan, ou reprendre au passage suivant.
- Un plan modifié : effacer **toutes** ses images, puis relancer.
- Sauvegarder `shots.js`, le script et les fichiers audio dans le dépôt **avant** le rendu. Jamais les images.
- Garder les travaux des autres dossiers intacts.

## Export
```
ffmpeg -framerate 24 -i fr/%05d.jpg -i mix.wav -c:v libx264 -preset slow -crf 19 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart -shortest final.mp4
```
Trop lourd pour l'envoi automatique : baisser `-maxrate` par paliers, jamais sous 3 M.

## Contrôle final : tout doit être coché avant de publier
**Image**
- [ ] 1920×1080, 24 i/s, durée entre 10:00 et 12:30, même durée pour l'image et le son
- [ ] Aucune image noire ou figée (`blackdetect`, `freezedetect` dans ffmpeg)
- [ ] Images 0, 1, 2, 5 et 30 s regardées en taille réelle
- [ ] Agent `whatif-oeil` : PASSE

**Son**
- [ ] −14 LUFS (±1), crête sous −1 dB, pas de trou de silence accidentel
- [ ] Chaque mot compris, musique bien présente

**Fond**
- [ ] Agent `whatif-verificateur` : FEU VERT
- [ ] Chiffres à l'écran = chiffres dits = chiffres du tableau
- [ ] Orthographe anglaise des textes à l'écran
- [ ] Le titre et la miniature tiennent leur promesse dans les 30 premières secondes

**Droits**
- [ ] Musique, sons et images : origine et licence notées dans le script
- [ ] Rien de la référence n'a été copié

**Publication**
- [ ] Bonne chaîne : VeryBounce YouTube
- [ ] Titre, description, chapitres recalés, tags, miniature, sous-titres .srt
- [ ] Créneau validé par `whatif-horaire`

S'il reste un point rouge et plus le temps de le corriger : **reporter au créneau suivant.** Une vidéo en retard vaut mieux qu'une vidéo ratée.
