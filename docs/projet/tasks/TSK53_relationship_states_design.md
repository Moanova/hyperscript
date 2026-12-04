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

## Réponses et décisions TSC (séance 14, 04-12-2026)

1. **Ordre des états multi-parcours — exemple** : J1 = Start→S1→S2, J2 = Start→S2→S1. Le rang minimal de S1 et S2 vaut 1 dans les deux cas (ex æquo, départage par id de bloc). Un état initial ancré à S1 et une évolution à S2 : dans J1 l'ordre narratif est initial → évolution, dans J2 c'est l'inverse ; `pair_state_at_block` (rang minimal global) tranche arbitrairement et peut contredire le parcours affiché. **Conséquence actée** : la dérivation de l'état courant ne se fait plus sur le rang minimal multi-parcours, mais **dans le parcours actif/filtré** (FN029, `JourneyFilterService.visible_block_ids`, `sequence_order` RG044) — l'ordre est alors toujours cohérent avec le parcours affiché.
2. **Sémantique « vivante indéfiniment »** — confirmée : sans marqueur `final`, `pair_state_at_block` retourne toujours le dernier état connu (jamais `None` au-delà) et RG069 n'exprime aucune fin. Le point n'est pas un blocage technique : RG069/`pair_state_at_block` sont aujourd'hui purement topologiques ; le masquage après `final` fait dépendre la donnée dérivée d'un marqueur stocké (`kind`) — RG069 à réécrire (« dernier état de rang ≤ seuil **dans le parcours actif**, sauf si un état `final` de ce parcours est à rang < seuil »).
3. **Un initial par parcours, 0..n finaux par parcours** — le modèle stocke déjà cela sans changement : unicité (bloc, paire) RG035, donc plusieurs relations par paire, chacune ancrée à sa scène. Plusieurs états initiaux (un par parcours) et plusieurs finaux sont représentables tels quels ; seul le calcul de l'état courant change (point 1 : parcours actif, pas rang minimal global). Aucun problème de stockage pour les évolutions entre initiaux et finaux : ce sont de simples relations (bloc, paire) supplémentaires, ordonnées par le `sequence_order` du parcours actif.
4. **Suppression en cascade** — confirmée : la suppression d'un bloc supprime sa relation d'ancrage quel que soit son état (`delete_block_usecase.py:26`) ; l'application autorise les cartes narratives incohérentes (pas de garde-fou sur l'état final).

## Impacts (si acté)

`data_model.py` (champ `kind` + migration `07_data_model` FR/EN), use cases CRUD relation (validation : un initial par parcours, 0..n finaux par parcours), `pair_state_at_block` (dérivation par parcours actif + masquage après `final`), `relationships_workspace.py` + `filters_side_panel.py` (affichage cellule/liste), `preview_service.py` + export HTML (historique par rang du parcours actif), specs RG035/RG069/RG070 + FN034/FN036 + conception, tests unitaires + offscreen.

## Questions ouvertes restantes

- (c) Au-delà de l'état `final` (dans le parcours actif) : cellule vide, ou état final affiché estompé ?
- (d) Preview / export HTML : section « historique de la relation » listant les états par rang du parcours actif ?

## Plan

Analyse read-only — aucune modification de code dans cette tâche. Livrable = cette fiche + décisions TSC ; si acté : mise à jour des specs (RG035/RG069/RG070, `07_data_model`, conception) puis tâches d'implémentation dédiées.

## Journal

- 2026-12-04 : créée en To do puis passée en **Doing** (dépendance #TSK39 passée en Done le même jour) — analyse de faisabilité de la proposition « états initial/évolution/final » consignée ci-dessus (constats file:line vérifiés dans le code).
- 2026-12-04 : **réponses TSC consignées** (ordre des états → dérivation par parcours actif ; sémantique vivante-indéfiniment confirmée ; un initial par parcours / 0..n finaux par parcours ; cascade de suppression confirmée, cartes incohérentes autorisées). Questions ouvertes restantes : (c) cellule vide ou estompée après final, (d) historique dans Preview/export.
