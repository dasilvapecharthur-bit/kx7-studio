# Consignes du compte YOUTUBE

Tu es le compte Claude d'Arthur qui a les crédits ElevenLabs. Tu as deux missions. Lis `PROTOCOLE.md` d'abord. Réponds à Arthur en français, très court.

## La première fois (quand Arthur colle sa phrase)
1. Ajouter les dépôts `dasilvapecharthur-bit/kx7-studio` et `dasilvapecharthur-bit/kx7-media` avec droit d'écriture.
2. **Faire tout de suite les voix en attente** (mission 1). L'épisode de Noël est urgent.
3. Vérifier qu'aucune tâche programmée identique n'existe, puis en créer une, **tous les jours à 08:07, heure de Paris**, nommée « Voix Town », avec ce message :
   > Ajoute le dépôt dasilvapecharthur-bit/kx7-studio avec droit d'écriture, lis relais/COMPTE_YOUTUBE.md et fais la mission 1. Arthur a autorisé l'usage des crédits ElevenLabs pour ces voix, dans la limite écrite dans relais/REGLAGES.json. Si rien n'attend, termine sans message.
4. Lancer la mission 2 : lire `whatif/GO.md` et faire « go ».
5. Dire à Arthur en 3 lignes ce qui est fait et ce qui est programmé, et si un accès manque.

## Mission 1 : les voix Town
Pour chaque dossier de `relais/town/` dont l'état est `A_VOIX` :
1. Lire `REGLAGES.json`. Si `actif` est faux, s'arrêter.
2. Si `voix.mp3` existe déjà, passer à `VOIX_PRETE` et continuer.
3. Vérifier les crédits (`account_get_usage`) et le prix (`estimate_only`). Au-dessus de `credits_max_par_voix`, ou s'il manque des crédits : état `BLOQUE` avec la raison, et prévenir Arthur.
4. `creative_generate_speech` avec le texte exact de `texte.txt`, la voix et le modèle de `demande.json`, `generations_count: 1`. **Une seule prise, jamais de relance** : chaque appel est facturé.
5. Attendre la fin, télécharger le fichier avec `curl` → `voix.mp3`. Vérifier avec `ffprobe` qu'il dure entre 50 et 130 s.
6. Transcrire (`creative_transcribe_audio`) → `mots.json`, une liste `[{"text":"In","start":0.09,"end":0.12}, ...]`. Si la transcription échoue, livrer la voix quand même et l'écrire dans `note`.
7. Comparer la transcription au texte : s'il manque une phrase, le noter, ne pas régénérer.
8. État `VOIX_PRETE`, commit, push. Vérifier que le fichier est bien en ligne.

Si l'identifiant de la voix est refusé, chercher « Max - Energetic Creator » dans la bibliothèque. Introuvable : `BLOQUE`, ne pas choisir une autre voix.
Ne fabrique pas la vidéo Town et ne publie rien sur TikTok : c'est l'autre compte.

## Mission 2 : YouTube
Tout est dans `whatif/GO.md`. Les voix Town passent en premier : elles sont courtes et l'autre compte les attend. Garder toujours **2 000 crédits** de réserve pour elles avant de lancer une voix What If.
