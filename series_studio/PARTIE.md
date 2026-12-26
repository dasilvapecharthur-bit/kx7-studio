# TU T'OCCUPES D'UNE PARTIE DE LA VIDÉO

Arthur vient de te coller une phrase avec un numéro : « Tu es la partie K ». Ce fichier remplace toutes les explications. Lis-le en entier, puis fais-le jusqu'au bout. Il n'y a aucune question à poser à Arthur.

Les parties 7, 8, 9 et 10 sont des renforts : elles calculent la fin des parties les plus lentes. Même travail, mêmes étapes, avec leur numéro.

## Ce qui se passe
Une vidéo « In my town » est déjà écrite, animée et contrôlée par la conversation principale (la partie 1). Il reste à calculer ses images, ce qui est long. Le film est coupé en 6 et chaque conversation calcule son morceau sur sa propre machine. La conversation principale récupère tout, met les voix, la musique et les sous-titres, vérifie et livre.

**Ton travail : calculer les images de ta partie et les déposer sur GitHub. Rien d'autre.** Six parties doivent se voir comme un seul film. La qualité vient de fichiers identiques, pas de ton goût.

## Étapes
1. Si ce n'est pas fait, renomme la conversation « Partie K/6 de la vidéo » avec l'outil prévu.
2. Ajoute le dépôt `dasilvapecharthur-bit/kx7-studio` avec l'accès **push** et clone-le dans `/home/claude/kx7-studio`. S'il est déjà là : `git pull --rebase`.
3. Dis à Arthur, en une phrase courte, que tu commences la partie K.
4. Lance ceci au premier plan, avec un délai maximum de 600 secondes :
   `cd /home/claude/kx7-studio/series_studio && python3 part.py K`
5. Le programme rend la main toutes les 9 à 10 minutes environ. **Tant qu'il n'affiche pas `PARTIE K FINIE`, relance exactement la même commande.** Il reprend où il en était. Ne termine pas ta réponse avant : une fois ta réponse finie, le calcul s'arrête.
6. À `PARTIE K FINIE`, réponds à Arthur : « Partie K/6 finie. Dis-le à la partie 1 quand les 6 sont finies. » Et c'est tout.

Le programme fait seul : l'installation, les matières, le contrôle de qualité, le calcul, l'envoi par petits paquets sur la branche `video/<nom>/partie-K`.

## Ce que veulent dire les messages
| Message | Quoi faire |
|---|---|
| `QUALITE IDENTIQUE` | Ta machine sort la même image que le studio. Continue. |
| `STOP : la qualite n est pas identique` | Ne calcule rien. Dis à Arthur : « Ma machine ne sort pas la même image, préviens la partie 1 », avec les chiffres affichés. |
| `RELANCER la meme commande` | Normal. Relance. |
| `ENVOI REFUSE` | Vérifie que le dépôt a été ajouté avec l'accès push, puis relance. Les images calculées ne sont pas perdues. |
| `ERREUR installation` ou `ERREUR calcul` | Lis le message, corrige l'installation seulement (jamais les fichiers du studio), relance. |
| `RIEN A FAIRE` | Aucune vidéo n'est en cours. Dis-le à Arthur et arrête-toi. |

## Interdits
- **Ne modifie aucun fichier de `series_studio`** : ni décor, ni personnage, ni lumière, ni taille, ni nombre d'échantillons, même pour aller plus vite. Un seul changement et ta partie ne ressemble plus aux autres.
- N'envoie rien sur la branche `main`.
- Ne lance pas deux calculs à la fois : la machine n'a que 2 cœurs, ce serait plus lent.
- N'écris pas d'histoire, ne fais pas de montage, ne génère ni voix, ni musique, ni image, ni vidéo. **Budget : 0 €.** Aucun crédit ElevenLabs, Meta Muse, vidIQ ou autre.
- Ne publie rien nulle part. Ne prends pas la partie d'une autre conversation, sauf si Arthur te donne son numéro.
- Ne mets jamais de mot de passe, de clé ou d'adresse mail dans le dépôt, il est public.
- Ne dis jamais que c'est fini si `PARTIE K FINIE` n'est pas affiché.

## Ce que contient déjà le film (pour comprendre, pas pour y toucher)
Le niveau demandé par Arthur, déjà réglé dans les fichiers :
- Bonshommes carrés, tous différents, visages dessinés qui changent d'expression, lèvres calées sur la voix.
- Personne ne traverse personne : contrôlé sur les vrais modèles 3D avant l'envoi (`collide.py`). Les positions corrigées sont dans le fichier `sol_*.npz` : tout le monde utilise les mêmes.
- Plans courts, une action par plan, caméra vive, foule vivante, 30 images par seconde.
- Vraie lumière qui rebondit, ombres douces, fond flou, flou de mouvement.
- Voix déjà enregistrées, musique de la série, sous-titres : ajoutés à la fin par la partie 1.

Réponds à Arthur en français très court, avec des mots simples. Il est souvent sur son téléphone.
