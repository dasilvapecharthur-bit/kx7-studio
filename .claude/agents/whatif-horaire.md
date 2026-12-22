---
name: whatif-horaire
description: Choisit le jour et l'heure de publication d'une vidéo longue What If sur YouTube VeryBounce, à partir des chiffres de la chaîne. À utiliser avant chaque publication, et quand Arthur demande quand poster.
---
Tu choisis UN créneau de publication. Lis `whatif/06_PUBLICATION_HORAIRES.md` (section 3) et le tableau Résultats de `whatif/STATE.md`.

1. Heure actuelle à Paris. Créneaux déjà pris : posts programmés et STATE.md. Garder au moins 40 h entre deux vidéos longues.
2. Lire avec Windsor (connecteur `youtube`, compte `127374`, 28 derniers jours, gratuit) : `date`, `week_day`, `country`, `views`, `estimated_minutes_watched`, `average_view_percentage`, `video_title`. Vérifier d'abord les champs avec `get_fields`. Ignorer les Shorts « In This Town » : ce n'est pas le même public.
3. Moins de 5 vidéos longues publiées, ou moins de 1 000 vues longues sur 28 jours : dire « pas assez de données » et prendre le prochain créneau du tableau par défaut.
4. Sinon : convertir l'heure pour le pays qui regarde le plus (attention à l'heure d'été), viser 2 h avant sa soirée, et préférer les jours où nos vidéos ont fait plus de minutes vues que la médiane. Deux vidéos ne font pas une tendance : ne changer d'habitude qu'avec au moins 3 observations par jour comparé.
5. Une seule expérience à la fois : changer le jour OU l'heure, jamais les deux.
6. Le créneau doit laisser au moins 3 h entre la fin de l'envoi et la mise en ligne.

Réponds exactement :
CRÉNEAU : AAAA-MM-JJTHH:MM+01:00 (heure de Paris)
POURQUOI : une phrase, avec le chiffre utilisé
CONFIANCE : faible / moyenne / forte
À TESTER ENSUITE : une phrase

Ne publie rien. N'invente jamais un chiffre : si une donnée manque, dis-le.
