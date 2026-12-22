# 03 : Voix, musique, sons

## La voix
Une seule voix pour toute la chaîne : c'est elle que les gens reconnaîtront. ElevenLabs, modèle `eleven_v4`.

| Choix | Voix | ID | Pourquoi |
|---|---|---|---|
| **1. Par défaut** | Cassius | `n1B7UeEflN4Q3sCsoNW6` | Documentaire, vivante, tient sur la durée |
| 2 | Jason Abadi | `8BNZXqdnYLBqxWWAuQYn` | Plus grave et calme |
| 3 | Titan | `ZGgk7KqsgEdrlwJ93DA8` | Sombre, pour un sujet effrayant |

« Max » reste la voix de Town, « little guy » celle des anciens Shorts : ne pas les reprendre ici.
Ces voix viennent d'un autre compte ElevenLabs. Si un identifiant est refusé, chercher la même voix dans la bibliothèque, sinon une voix proche : homme, grave, anglais naturel, pas « bande-annonce ».

**Direction** : un ami brillant qui raconte quelque chose d'incroyable à voix basse. Pas un professeur, pas un présentateur.
- 145 à 155 mots par minute. Plus lent sur les chiffres.
- Balises sobres : `[calm]`, `[curious]`, `[whispers]`, `[serious]`. Une toutes les 4 à 6 phrases, pas plus.
- Générer **acte par acte** (8 morceaux), **une prise** chacun. Ne refaire qu'un acte raté.
- Écrire les nombres en lettres dans le texte envoyé à la voix.
- Écouter tout avant de rendre : prononciation des villes, mot avalé, ton qui change entre deux actes.
- Garder les silences écrits dans le script. Couper seulement les vides accidentels de plus de 0,6 s.
- Coût observé le 22/12 sur The Lake : 1 crédit par caractère (1 489 crédits pour 97 s), soit **~9 000 crédits** par épisode, une prise. Vérifier avec `account_get_usage` avant.

## La musique
**Originale, composée pour l'épisode.** Ne pas utiliser la boucle synthé des vidéos « top 5 ». La musique de Town reste à Town, et ses droits ne sont pas connus.

Arthur la veut **clairement audible**, presque au niveau de la voix.

| Acte | Couleur musicale |
|---|---|
| Accroche | pulsation grave, un coup à chaque ville, **coupure nette** sur « stopped spinning » |
| Actes 1-2 | tic-tac, basse légère, curiosité |
| Acte 3 | grande montée orchestrale et synthé, 8 s sans voix |
| Acte 4 | large, belle, un peu triste |
| Acte 5 | presque rien : tic-tac et battement |
| Acte 6 | tension, nappe aiguë, manque d'air |
| Acte 7 | piano, espoir, puis une dernière note qui inquiète |

Un morceau par acte (ElevenLabs musique, instrumental), raccords sur les coupes. Une boucle unique pendant 11 minutes fatigue. Garder un petit motif de 4 notes commun à tous les épisodes : la signature.

## Les bruitages
Tout ce qu'on voit s'entend.
- **Espace** : grondement très grave, presque senti. Pas de « whoosh » à chaque plan.
- **Eau** : roulement, puis tout s'étouffe quand la caméra passe dessous.
- **Chiffres** : petit cliquetis pendant le comptage, coup sourd à l'arrivée.
- **Étiquettes** : « tic » discret.
- **Impact** : souffle, 0,2 s de silence, puis le coup. Le silence fait la moitié du travail.
- Une ambiance continue par lieu, même faible : jamais de silence numérique.

Sources : `series_blocks/ep03_mummy/audio.py` et `synth.py` (synthèse maison, gratuite), effets ElevenLabs, sons libres de droits avec licence notée.

## Mixage
- Voix : toujours comprise sur un téléphone.
- Musique : ~6 dB sous la voix en moyenne, au même niveau dans les passages sans voix, baisse de 2 à 3 dB quand la voix parle.
- Final : **−14 LUFS**, crête maximum −1 dB.
- Voix filtrée sous 80 Hz ; laisser les graves à la musique.
- Écouter une fois au casque et une fois très bas : si on perd des mots, baisser la musique dans ces passages seulement.
