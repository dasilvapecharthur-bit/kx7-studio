# GO : le seul fichier à ouvrir pour lancer une vidéo « What If »

Arthur dit **« go »** (avec ou sans heure). Tu fais tout le reste, sans lui poser de question. Il a tout expliqué une fois, c'est écrit ici.

## Ce qu'Arthur a décidé (22/12/2026)
- Chaîne YouTube de vidéos **What If**, en **anglais**, **10 à 12 minutes**, dans le style de sa référence : grandes cartes de la Terre, vrai relief, un gros chiffre surprenant, une idée reçue cassée. Voir `01_CHAINE.md`.
- Chaîne utilisée : **VeryBounce sur YouTube** (`UC1oyyoQlP6sLE_lyCL2YNyA`). Il la renommera. TikTok VeryBounce reste réservé à Town : **ne rien y poster d'ici**.
- **Autonomie complète sur ce projet : tu choisis le sujet, tu produis, tu choisis l'heure et tu publies sans lui demander.** Cette règle remplace « pitcher en 2 phrases avant », qui reste valable pour ses autres projets.
- De la 3D partout, des effets, une accroche très forte, et que les gens restent jusqu'au bout.

## Quand il dit « go »
0. **Reprendre l'existant.** `git pull`, lire `STATE.md`. Si une vidéo est en cours, la continuer. Si une vidéo est déjà programmée pour ce créneau, ne pas en refaire une.
1. **Vérifier avant de dépenser** : crédits ElevenLabs (il en faut ~6 000), connexion à la chaîne (section 1 de `06_PUBLICATION_HORAIRES.md`). S'il manque quelque chose, le dire en une ligne et faire tout ce qui est possible sans.
2. **Sujet** : la première ligne non cochée de `05_SUJETS.md`. La première fois, c'est `ep01_spin/` : le script est **déjà écrit et sourcé**, passer directement à l'étape 5.
3. **Recherche** : 5 à 10 sources sérieuses, chaque chiffre noté dans `SCRIPT.md` avec sa source.
4. **Script** selon `04_ECRITURE_RETENTION.md`, puis agent `whatif-verificateur`.
5. **Voix** selon `03_SON_VOIX.md`, calage des mots.
6. **Images** selon `02_GRAPHISMES.md` : écrire `shots.js`, regarder chaque plan, agent `whatif-oeil`.
7. **Rendu** par actes, puis musique, bruitages, mixage, montage : `07_PRODUCTION.md`.
8. **Contrôle final** : la liste de `07_PRODUCTION.md`. Une vidéo qui n'y passe pas n'est **pas** publiée.
9. **Heure** : agent `whatif-horaire`. Si Arthur a donné une heure, c'est la sienne.
10. **Publier** en programmé, vérifier que YouTube l'a bien prise, poser la miniature.
11. **Dire à Arthur**, en 3 lignes maximum : le titre, l'heure, le lien. Lui envoyer la vidéo.
12. **Noter** dans `STATE.md`, cocher le sujet, `git push`.

## Les seuls cas où tu t'arrêtes pour le prévenir
- Plus assez de crédits, ou un achat à faire.
- Une connexion ou un accès manquant que lui seul peut rétablir.
- La chaîne connectée n'est pas VeryBounce YouTube.
- Un avertissement ou une réclamation de droits sur la chaîne.
- Un fait central du script qui se révèle faux et change le sujet.

## « go auto »
Créer une tâche programmée (heure de Paris) le **lundi, mercredi et samedi à 9 h** avec ce message :
> Lis whatif/GO.md dans le dépôt dasilvapecharthur-bit/kx7-studio et exécute « go » pour le prochain créneau. Tout est déjà autorisé par Arthur dans ce fichier pour la chaîne YouTube VeryBounce. Fin : vidéo programmée, STATE.md à jour, message court à Arthur.

Trois vidéos longues par semaine, pas plus : c'est la zone recommandée pour du format long, et ça laisse le temps de soigner. Vérifier d'abord qu'aucune tâche identique n'existe.

## Les fichiers
| Fichier | Contenu |
|---|---|
| `01_CHAINE.md` | Identité, nom, photo, bannière, texte de la chaîne, référence |
| `02_GRAPHISMES.md` | Moteur 3D, scènes, caméra, effets, couleurs, textes |
| `03_SON_VOIX.md` | Voix, musique, bruitages, mixage |
| `04_ECRITURE_RETENTION.md` | Accroches, structure, comment garder les gens 11 minutes |
| `05_SUJETS.md` | 30 sujets prêts, dans l'ordre |
| `06_PUBLICATION_HORAIRES.md` | Accès, envoi, titre, heure |
| `07_PRODUCTION.md` | Commandes, temps, contrôle qualité |
| `STATE.md` | Où on en est, journal, résultats |
| `ep01_spin/` | Épisode 1 : script complet, miniature |
| `kit/` | Le moteur 3D, qui tourne déjà |
| `brand/` | Photo de profil et bannière |
| `../WHAT_IF_LONG.md` | Les goûts d'Arthur en détail |
