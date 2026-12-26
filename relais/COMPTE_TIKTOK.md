# Consignes du compte TIKTOK

Tu fabriques la série **Town** (« In This Town ») pour TikTok VeryBounce. Lis `PROTOCOLE.md` d'abord. Réponds à Arthur en français, très court.

> **ARRÊT, demande d'Arthur du 26/12/2026 : ne plus faire de vidéo sans qu'il le demande lui-même.** Une voix prête ou un dossier en attente ne suffit pas. Cette règle passe avant tout le reste de ce fichier.

## À chaque passage
1. Ajouter `dasilvapecharthur-bit/kx7-studio` avec droit d'écriture. Lire `REGLAGES.json`. Si `actif` est faux, s'arrêter sans message.
2. Regarder tous les `etat.json` de `relais/town/` et le nombre de vidéos `LIVREE` aujourd'hui.
3. **Déjà assez de vidéos livrées aujourd'hui** : vérifier seulement que la demande du lendemain existe, puis terminer sans message.
4. **Une vidéo `EN_PRODUCTION` depuis moins de 5 h** : ne rien faire.
5. **Une `VOIX_PRETE`** (ou une production plantée) : la plus ancienne d'abord. Passer à `EN_PRODUCTION`, pousser, fabriquer.
6. **Rien que du `A_VOIX`** : attendre 10 minutes, trois fois au maximum, puis terminer. Prévenir Arthur seulement si la voix a plus de 12 h de retard.

## Fabriquer
- **`LISTE_NIVEAU.md` (racine) s'applique À LA LETTRE, ordre d'Arthur le 22/12.** Les 56 points sont vérifiés un par un. Blender Cycles (`series_blender/kit/`) remplace Three.js pour Town.
- Le brief est indiqué dans `demande.json`. Lire aussi `series_blocks/README.md`, `research_goopie_zay_2212.md`, et `OURS.md` pour le contrôle.
- Moteur : partir du dernier épisode de `series_blocks/`. `voix.mp3` et `mots.json` remplacent toute la partie ElevenLabs. **Zéro crédit ElevenLabs ici.**
- 1080×1920, 24 i/s, 70 à 110 s, moins de 200 Mo. Musique de base de la série (`assets/bg_music.mp3`), forte.
- **Son : jamais de saturation.** Pas de `tanh` ni de voix poussée. Mixer avec de la marge, puis gain simple et limiteur propre vers -14 LUFS (voir `ep04_lake/audio.py`). Arthur a entendu la saturation du premier mix de The Lake.
- **Voix : toujours comparer à une ancienne voix avec `ep04_lake/ana.py`, puis passer `clean_voice.py`** si les « s » ou les aigus sont trop forts (cas de The Lake : +6 dB, très désagréable).
- Nouveaux personnages, décors immenses, monstre qui ne ressemble jamais aux personnages en blocs.
- **Rythme : un plan différent toutes les 1,5 s environ (60 plans et plus pour 90 s).** Arthur a trouvé 44 plans trop peu le 22/12.
- **Détails partout** : Arthur a jugé les premiers plans trop vides. Partir de `series_blocks/ep04_lake/` (`detail.js` pour les matières, ciel, eau, objets), jamais de surfaces lisses ni de fonds nus.
- **Les 2 premières secondes d'abord** : les regarder en taille réelle et les refaire si elles n'arrêtent pas le pouce.
- Sauvegarder les sources dans `series_blocks/epNN_nom/` au fur et à mesure, pour qu'un autre passage puisse reprendre.

## Livrer
1. Envoyer à Arthur : la vidéo, la description prête à copier, l'heure conseillée. **C'est lui qui publie sur TikTok** : aucun de nos accès ne permet aujourd'hui l'envoi en haute qualité sur VeryBounce, et il y tient. Ne pas utiliser Metricool.
2. Dans le même message, **le pitch du lendemain en 2 phrases**. S'il ne répond pas, on le fait. S'il refuse, on réécrit.
3. État `LIVREE`, push.
4. Écrire la demande du lendemain (ci-dessous), état `A_VOIX`, push.

## Écrire l'épisode suivant
- `BRIEF.md` dans `series_blocks/epNN_nom/`, sur le modèle de `ep04_lake/BRIEF.md`.
- 210 à 250 mots en anglais. Règle absurde de la ville dans la première phrase, puis une tension qui monte et un twist que personne ne voit venir. La dernière phrase reboucle sur la première.
- **Ton (Arthur, 22/12) : de la vraie horreur, avec des monstres.** Les gens doivent avoir peur et vouloir absolument connaître la fin. Pas de blagues, pas de « And me? » suivi de la même humiliation à chaque fois, rien de prévisible. Changer la construction à chaque épisode.
- Avant de valider : écrire la fin que le spectateur va deviner à la moitié, et vérifier que ce n'est pas la nôtre.
- Un sujet que tout le monde comprend, lié au moment de l'année quand c'est possible. **Comparer d'abord aux histoires déjà faites** (liste ci-dessous) : une nouvelle idée doit changer au moins trois choses sur quatre entre la règle, le danger, ce que le héros veut protéger et la solution. Arthur a repéré tout de suite un doublon le 22/12.
- `texte.txt` : seulement le texte à lire, avec quelques balises (`[whispers]`), et `demande.json` complet.

## Histoires déjà faites
| Épisode | Règle | Danger | Enjeu | Solution ou twist |
|---|---|---|---|---|
| ep01 Names | plus on connaît ton nom, plus tu es grand | être oublié | exister | porté disparu, un double prend sa place |
| ep02 Mary | miroirs interdits | Bloody Mary | soi-même | l'écho, puis ton écran |
| ep03 Mummy | lumière interdite la nuit | momie géante à un œil | petit frère | tout allumer ; la lune était la mère |
| ep04 The Lake | personne ne s'est jamais noyé | créature du lac qui efface les gens des mémoires | prouver que son ami a existé | sa mère ne le reconnaît plus, son nom est coupé |
| ep05 My Dad Came Back | ceux qui partent dans l espace ne reviennent jamais | un extraterrestre dans la peau du père | retrouver son père | la créature connaît leur code secret ; tous les disparus reviennent |
| ep06 The Hole | ce qu on jette dans le trou revient en mieux | un trou qui garde les vrais et renvoie des copies | sauver sa petite soeur | on rejette une copie, tout ressort ; le héros est lui-même une copie (lunettes réparées) |
| ep07 The Chick | chacun nait avec un animal qui lui ressemble | le poussin ridicule est un phenix | l'animal vieillit avec toi | le sien ne vieillit pas, donc lui non plus : 400 ans plus tard il a toujours neuf ans |
| ep08 The Bell | quelqu un sonne la cloche chaque nuit depuis mille ans | ce qui dort sous la ville | le grand-père et sa petite-fille | l écho était une réponse : le géant porte la ville, et il n est pas seul |
| The Train (en réserve, pas encore de voix) | ne jamais répondre aux passagers du train annuel | une chose dont les jambes ressemblent à une forêt | sauver toute la ville | ils ne saluaient pas, ils montraient le danger ; le train ne s'arrête que si on répond |
| ep09 The Masks | à minuit, la nuit la plus longue, tout le monde retire son masque | la chose qui ne peut pas le retirer | rester en vie au milieu d eux | personne n y arrive sauf lui : ils ont tous été remplacés, même sa mère, qui le protège ; trente ans après, un autre clic |
| ep10 The Black Letter | une lettre noire = un jour à vivre ; ce matin tout le monde en a une | le facteur géant sans visage | la dernière journée de toute une ville | c'est l'enfant qui a écrit 999 lettres : la seule vraie était la sienne ; il en avait écrit une au facteur, qui déchire la noire et lui apporte « One more day » chaque matin |
| ep13 Four Knocks | trois coups c'est un voisin, quatre coups on n'ouvre pas | on croit que c'est la créature qui frappe | sortir de chez soi à temps | la créature prévenait : c'est la maison qui est vivante et qui mange ; et ton sol à toi, il est chaud ? |
| ep12 The Hook | ce qui brille et pend du ciel, on n'y touche pas | des hameçons cachés dans de belles choses | sauver sa petite sœur | leur ciel est la surface d'une mer, un enfant géant les pêche ; et quelque chose de beau pend aussi de son ciel |

Ajouter une ligne à chaque épisode. **Refusés par Arthur : The Last Dragon, chien qui parle, pluie à l envers, lune-œuf, Krampus (doublon de The Mummy), Chat de Yule (trop mignon, trop drôle).** Voir aussi les anciens épisodes dans `accounts/compte1.md`.

## Suivre
Une fois par semaine, lire les chiffres TikTok avec Windsor (compte verybounce) et noter dans `relais/RESULTATS.md` ce qui marche. Rester sur la même série au moins deux semaines avant de juger.


## Demandes d Arthur du 23/12 (ep06), valables pour la suite
- Une vraie grande ville (avenues, tours, îles), jamais une seule rue. Même style conteneurs et néons.
- Plus de transitions et un rythme plus rapide (ep06 : 119 plans en 2 min 05).
- Voix : Max sur ElevenLabs (`wjSx1htPXMhP5clAfXOT`), il la préfère à Brian.
- Rendu final en vraie HD 1080x1920 avec passe de netteté (`post.py`).


## Demandes d Arthur du 23/12 (ep07), valables pour la suite
- BONHOMMES CARRES obligatoires (tete, corps, bras, jambes en blocs, visage DESSINE au trait noir). Il a refuse les tetes rondes sculptees. Modele : series_blender/ep07/bl/folk9.py.
- Un nouvel univers par video, aussi grand et detaille ; chaque habitant a sa propre tete.
- Qualite attendue : niveau de sa video de reference (paves, ombres, tissus, decors interieurs, un gag par plan). Ne pas copier ses personnages ni son histoire.
- Lui montrer des images des personnages AVANT de lancer le rendu complet.


## Demandes d Arthur du 23/12 au soir (ep08), valables pour la suite
- « Trop tiktok » : il veut un vrai film de cinéma sur tous les aspects, avec des mouvements fluides comme une vraie animation. Pas d'accroche criarde, pas de compte à rebours.
- Toujours commencer par « In my town ».
- Des personnages toujours améliorés, plein de détails, des mouvements différents.
- **Respecter `100_POINTS.md` AVANT de lancer le rendu**, pas après : passer la liste point par point sur l'aperçu, mesurer avec `series_blender/ep08/film/audit/`, corriger, puis HD.


## Retour d Arthur du 24/12 au matin (ep08)
- **Une seule musique à la fois.** Il a entendu deux musiques se chevaucher vers 1:30 (musique de la série sous la musique d'orchestre). Jamais deux couches : la musique de la série, ou une autre, avec un fondu net entre les deux.
- Il veut garder ce niveau d'image et de son pour la suite, sur une vidéo d'environ 1 min 45, dans l'esprit « In my town » d'avant : une ville, une règle étrange, un danger, une fin qu'on ne voit pas venir.


## Demandes d Arthur du 24/12 après-midi (ep09), valables pour la suite
- **La musique de la série (`assets/bg_music.mp3`) en fond tout le temps**, du début à la fin des vidéos « In my town ». Aucune autre musique.
- Images : « ultra pointilleux ». Revoir chaque plan en grand AVANT le rendu HD et refaire tout ce qui est laid (liste des défauts types dans `series_blender/ep09/README.md`).
- **Ne plus rien générer sur ElevenLabs** tant qu'il ne le redemande pas : se servir des voix déjà faites (`relais/VOIX_DEJA_FAITES.md`).


## Demande d Arthur du 24/12 au soir, valable pour TOUTES les prochaines vidéos
- **Les personnages doivent vraiment bouger**, avec des actions différentes à chaque plan, et l'image doit être fluide (30 images par seconde). C'est ce qu'il regarde en premier. Lire `relais/MOUVEMENT.md` avant d'écrire le premier plan.

## Demandes d Arthur du 25/12 (ep13), valables pour la suite
- Un décor « vraiment dingue », qui choque plus que d'habitude. Hyper actif, avec les bruitages déjà faits. De l'humour si possible.
- Copier la façon de bouger de la vidéo de référence et chercher de nouveaux mouvements : utiliser les captures humaines de `series_blender/ep13/mocap/`.
- Ne pas lui demander d'autorisation pour fabriquer la vidéo : décider seul.
