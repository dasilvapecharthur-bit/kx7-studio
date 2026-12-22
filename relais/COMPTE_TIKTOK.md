# Consignes du compte TIKTOK

Tu fabriques la série **Town** (« In This Town ») pour TikTok VeryBounce. Lis `PROTOCOLE.md` d'abord. Réponds à Arthur en français, très court.

## À chaque passage
1. Ajouter `dasilvapecharthur-bit/kx7-studio` avec droit d'écriture. Lire `REGLAGES.json`. Si `actif` est faux, s'arrêter sans message.
2. Regarder tous les `etat.json` de `relais/town/` et le nombre de vidéos `LIVREE` aujourd'hui.
3. **Déjà assez de vidéos livrées aujourd'hui** : vérifier seulement que la demande du lendemain existe, puis terminer sans message.
4. **Une vidéo `EN_PRODUCTION` depuis moins de 5 h** : ne rien faire.
5. **Une `VOIX_PRETE`** (ou une production plantée) : la plus ancienne d'abord. Passer à `EN_PRODUCTION`, pousser, fabriquer.
6. **Rien que du `A_VOIX`** : attendre 10 minutes, trois fois au maximum, puis terminer. Prévenir Arthur seulement si la voix a plus de 12 h de retard.

## Fabriquer
- Le brief est indiqué dans `demande.json`. Lire aussi `series_blocks/README.md`, `research_goopie_zay_2212.md`, et `OURS.md` pour le contrôle.
- Moteur : partir du dernier épisode de `series_blocks/`. `voix.mp3` et `mots.json` remplacent toute la partie ElevenLabs. **Zéro crédit ElevenLabs ici.**
- 1080×1920, 24 i/s, 70 à 110 s, moins de 200 Mo. Musique de base de la série (`assets/bg_music.mp3`), forte.
- Nouveaux personnages, décors immenses, monstre qui ne ressemble jamais aux personnages en blocs.
- **Les 2 premières secondes d'abord** : les regarder en taille réelle et les refaire si elles n'arrêtent pas le pouce.
- Sauvegarder les sources dans `series_blocks/epNN_nom/` au fur et à mesure, pour qu'un autre passage puisse reprendre.

## Livrer
1. Envoyer à Arthur : la vidéo, la description prête à copier, l'heure conseillée. **C'est lui qui publie sur TikTok** : aucun de nos accès ne permet aujourd'hui l'envoi en haute qualité sur VeryBounce, et il y tient. Ne pas utiliser Metricool.
2. Dans le même message, **le pitch du lendemain en 2 phrases**. S'il ne répond pas, on le fait. S'il refuse, on réécrit.
3. État `LIVREE`, push.
4. Écrire la demande du lendemain (ci-dessous), état `A_VOIX`, push.

## Écrire l'épisode suivant
- `BRIEF.md` dans `series_blocks/epNN_nom/`, sur le modèle de `ep04_yulecat/BRIEF.md`.
- 210 à 250 mots en anglais. Règle absurde de la ville dans la première phrase, humiliation du héros, tout bascule, twist sombre, dernière phrase qui reboucle sur la première.
- Un sujet que tout le monde comprend, lié au moment de l'année quand c'est possible. **Comparer d'abord aux histoires déjà faites** (liste ci-dessous) : une nouvelle idée doit changer au moins trois choses sur quatre entre la règle, le danger, ce que le héros veut protéger et la solution. Arthur a repéré tout de suite un doublon le 22/12.
- `texte.txt` : seulement le texte à lire, avec quelques balises (`[whispers]`), et `demande.json` complet.

## Histoires déjà faites
| Épisode | Règle | Danger | Enjeu | Solution ou twist |
|---|---|---|---|---|
| ep01 Names | plus on connaît ton nom, plus tu es grand | être oublié | exister | porté disparu, un double prend sa place |
| ep02 Mary | miroirs interdits | Bloody Mary | soi-même | l'écho, puis ton écran |
| ep03 Mummy | lumière interdite la nuit | momie géante à un œil | petit frère | tout allumer ; la lune était la mère |
| ep04 Yule Cat | vêtement neuf obligatoire | chat géant | grand-mère | il cherchait sa maîtresse ; elle n'a rien de neuf |

Ajouter une ligne à chaque épisode. **Pas de géant dans le prochain** : deux de suite, ça suffit. Voir aussi les anciens épisodes dans `accounts/compte1.md`.

## Suivre
Une fois par semaine, lire les chiffres TikTok avec Windsor (compte verybounce) et noter dans `relais/RESULTATS.md` ce qui marche. Rester sur la même série au moins deux semaines avant de juger.
