# TSK53 — Analyse conception : états des relations (initial / évolutions / final)

- **Statut** : Doing (04-12-2026) ; dépend de #TSK39 (Done 04-12-2026).
- **Origine** : point 6 de la fiche TSK39 (séance 14, 04-12-2026) — la matrice « Relationships » ne permet pas de gérer l'évolution des relations (début/fin) : impossible de signaler qu'une relation réelle (Océane–Lucas) ou supposée (Chloé–Lucas, Léane–Maxime) a un début et une fin.

## Proposition TSC (séance 14)

Ajouter un **état** aux relations : `initial`, `évolution` (1, 2, 3…), `final`. À chaque scène, le **dernier état** de la relation est restitué dans la matrice de la vue « Relationships » (à partir de la scène d'ancrage) ; au-delà de la scène d'ancrage de l'état `final`, la relation n'est plus matérialisée. Option initialement évoquée : visualisation de l'historique de la relation.

## Faisabilité — constats (vérifiés dans le code)

Le modèle accueille déjà la notion d'états, sans agrégat nouveau :

- RG035 = unicité **(bloc, paire)** et non (paire) : plusieurs relations par paire existent déjà, une par bloc d'ancrage (`data_model.py:167-176`, `Relationship.block_id`).
- `RelationshipService.pair_state_at_block` (`core/services/relationship_service.py:101-114`) dérive déjà l'« état de la paire au bloc » = relation ancrée au dernier bloc de rang ≤ rang du bloc (rang minimal multi-parcours, RG069) — c'est exactement le mécanisme « dernier état restitué à la scène » de la proposition, aujourd'hui sans sémantique d'état (pas de début/fin).
- La suppression d'un bloc entraîne en cascade ses relations ancrées (`usecases/view_management/delete_block_usecase.py:26`).

Donc : un état = une `Relationship` + un champ `kind` (`initial`/`evolution`/`final`). **Faisable**, impact moyen.

## Points de vigilance / problèmes de cohérence

1. **Ordre des états** : le rang est le rang minimal sur tous les parcours (`RelationshipService.block_min_rank`, RG069). Si les états d'une paire sont ancrés sur des blocs de parcours différents, l'ordre « dernier état » suit ce rang minimal — cohérent avec la liste des blocs du panneau latéral, mais à documenter ; alternative : contraindre tous les états d'une paire au même parcours.
2. **Sémantique « final »** : sans marqueur explicite, toute relation est vivante indéfiniment. Le masquage au-delà de l'ancrage du `final` modifie `pair_state_at_block` et RG069 (donnée dérivée avec condition de fin) — à acter dans la spec.
3. **Validation** : exactement un `initial` par paire, au plus un `final`, évolutions ordonnées entre les deux (ordre implicite par le rang des blocs d'ancrage). Le modèle ne connaît pas les rangs → validation dans les use cases CRUD relation, pas dans `__post_init__`.
4. **Suppression du bloc d'ancrage** : si l'état `final` disparaît en cascade, la relation redevient « sans fin » — règle à définir (interdire la suppression du bloc d'ancrage d'un état final tant que la relation existe, ou accepter et documenter).
5. **Impacts** : `data_model.py` (champ `kind` + migration `07_data_model` FR/EN), use cases `create/update/delete_relationship_usecase`, `pair_state_at_block` (masquage après final), `relationships_workspace.py` + `filters_side_panel.py` (affichage cellule/liste), `preview_service.py` + export HTML (historique par bloc), specs RG035/RG069/RG070 + FN034/FN036 + conception, tests unitaires + offscreen.

## Questions ouvertes pour TSC

- (a) État = relation (bloc, paire) + `kind` (recommandé : modèle plat, pas d'agrégat) vs relation agrégée avec liste d'états ordonnés ?
- (b) Ordre des états = rang minimal multi-parcours (cohérent avec la liste des blocs) ou contrainte « même parcours » pour tous les états d'une paire ?
- (c) Au-delà de l'état `final` : cellule vide, ou état final affiché estompé ?
- (d) Preview / export HTML : section « historique de la relation » listant les états par rang ?

## Plan

Analyse read-only — aucune modification de code dans cette tâche. Livrable = cette fiche + décisions TSC ; si acté : mise à jour des specs (RG035/RG069/RG070, `07_data_model`, conception) puis tâches d'implémentation dédiées.

## Journal

- 2026-12-04 : créée en To do puis passée en **Doing** (dépendance #TSK39 passée en Done le même jour) — analyse de faisabilité de la proposition « états initial/évolution/final » consignée ci-dessus (constats file:line vérifiés dans le code).
