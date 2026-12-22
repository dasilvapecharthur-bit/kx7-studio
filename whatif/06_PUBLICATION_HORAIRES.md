# 06 : Publier, et à quelle heure

## 1. Vérifier l'accès (à chaque « go », gratuit)
- **vidIQ** : `vidiq_social_account_list` doit montrer YouTube `UC1oyyoQlP6sLE_lyCL2YNyA` avec `canPublish: true`.
- **Windsor** : le connecteur `youtube`, compte `127374`, est bien la chaîne **verybounce** (vérifié le 22/12).

**Si le compte affiché est « the origin story » (`UCqqJkP5K4augomO4VEZRyKQ`), STOP** : ce n'est pas la bonne chaîne. C'est le cas du vidIQ de l'autre compte Claude au 22/12.
Si vidIQ n'a pas VeryBounce YouTube : demander à Arthur de connecter la chaîne dans vidIQ, et continuer la production en attendant.

## 2. Envoyer la vidéo
Une vidéo de 11 minutes est lourde. Dans l'ordre :

| Taille | Chemin |
|---|---|
| moins de 95 Mo | fichier dans le dépôt `kx7-media`, puis `vidiq_video_upload` avec l'adresse `raw.githubusercontent.com` |
| 95 à 299 Mo | pièce jointe d'une *release* GitHub de `kx7-media` (`gh release create`), puis `vidiq_video_upload` avec cette adresse. **Jamais testé : essayer d'abord avec un petit fichier** |
| échec des deux | envoyer le MP4 à Arthur avec titre, description, miniature prêts : il met en ligne depuis son téléphone |

- Viser **moins de 280 Mo**, soit ~3,3 Mbit/s pour 11 minutes. Si l'image se dégrade dans les plans sombres, préférer l'envoi par Arthur à une vidéo moche.
- L'envoi YouTube par Windsor est limité à 100 Mo et avait échoué en novembre.
- Débit mesuré sur l'ouverture de test : ~4,5 Mbit/s, soit ~370 Mo pour 11 minutes. Il faudra donc réduire pour passer par vidIQ.
- `kx7-media` est public : la vidéo y est visible avant sa sortie. La retirer une fois en ligne.

**Publication** : `privacyStatus: private` + `publishAt` avec le fuseau (`+01:00` en hiver, `+02:00` en été). « public + publishAt » met en ligne tout de suite : erreur déjà faite.
Ne pas mettre `#shorts`. `made_for_kids: false`.
**Miniature** : `vidiq_update_video_thumbnail` ou l'action Windsor équivalente, JPG de moins de 2 Mo.
**Après** : vérifier l'état jusqu'à « programmée ». Jamais deux envois du même fichier.

## 3. L'heure
Il n'existe pas d'heure magique, et YouTube dit que l'heure n'influence pas les résultats sur la durée. Elle aide surtout au démarrage.

**Au début, sans données** (public visé : États-Unis) :
| Jour | Heure de Paris | Équivalent New York | Pourquoi |
|---|---|---|---|
| **Dimanche** | **16:00** | 10:00 | meilleur créneau long format chez Buffer (1,8 M de vidéos), meilleur jour chez vidIQ (40 M) |
| Samedi | 20:00 | 14:00 | deuxième meilleur jour chez vidIQ |
| Mardi | 20:00 | 14:00 | bon jour de semaine chez Buffer |
| Mercredi | éviter | | dernier ou avant-dernier dans les deux études |

La vidéo doit être **envoyée au moins 3 h avant** : traitement HD, vérification des droits, marge en cas d'erreur.

**Ensuite, avec nos chiffres** : c'est le travail de l'agent `whatif-horaire`.
- Ce qu'il peut lire : vues, durée moyenne, pays, appareils, source de trafic, **jour par jour** (Windsor, connecteur `youtube`).
- Ce qu'il ne peut **pas** lire : la carte « Quand vos spectateurs sont sur YouTube », heure par heure. Elle n'existe que dans YouTube Studio > Audience, et demande un peu d'audience. Quand elle apparaît, une seule capture d'écran d'Arthur par mois suffit.

## 4. Après la publication
| Quand | Regarder | Si c'est faible |
|---|---|---|
| +24 h | impressions, taux de clic | changer la miniature (une seule chose) |
| +48 h | durée moyenne, % à 30 s | noter pour le prochain script, ne pas toucher à la vidéo |
| +7 j | vues, abonnés gagnés, sources | ajuster l'ordre des sujets |

Repères de départ : taux de clic au-dessus de 5 %, plus de 60 % encore là à 0:30, plus de 40 % de durée moyenne. Ce sont des objectifs, pas des moyennes officielles ; les remplacer par nos propres chiffres après 5 vidéos.

Répondre aux commentaires : préparer les réponses, ne rien envoyer au nom d'Arthur sans son accord.

## 5. Monétisation
- Pubs en milieu de vidéo possibles à partir de 8 minutes : laisser une coupure naturelle à la fin des actes 2, 4 et 5.
- YouTube ne paie pas les contenus fabriqués en série, génériques ou répétitifs, IA ou non. Notre protection : un calcul original, un angle nouveau et une structure différente à chaque épisode.
- Répondre honnêtement à la question « contenu modifié ou synthétique ». Des animations clairement irréalistes n'en ont en général pas besoin ; une scène qui pourrait passer pour un vrai événement, oui.

Sources des horaires : Buffer (juillet 2026), vidIQ (juin 2026), Metricool (2 à 4 vidéos longues par semaine).
