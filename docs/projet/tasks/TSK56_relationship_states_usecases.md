# TSK56 — Services et use cases du mécanisme états de relation (RG071–RG077)

- **Statut** : Review (07-12-2026, après implémentation + tests) ; dépend de #TSK55 (Review 07-12-2026).
- **Origine** : macro-conception TSK54 (Done) — RG071–RG077, FN034/FN040, SU011/SU013.
- **Périmètre** : couche règles métier Qt-free (RG058) uniquement — pas d'UI (TSK57). RG075/RG076/RG077 (filtres, cascades) sont déjà en place depuis TSK55 ; TSK56 ajoute RG072 (ancrage selon le type) et RG073/RG074 (transitions d'état : unicité de la paire ordonnée, refus de cycle par parcours) plus les use cases FN040.
- **Décision actée (07-12-2026, TSC)** : ancrage des états `evolution`/`pivot`/`condition` **libre** — tout bloc narratif convient (RG072/SU011/FN034 FR/EN mis à jour en conséquence ; le point ouvert est clos).

## À faire

1. **`RelationshipService`** (pur, Qt-free) :
   - `block_min_rank(nm, block_id)` + `ordered_anchor_block_ids(nm)` — ordre de la liste des blocs d'ancrage du dialogue (FN034 : rang minimal sur tous les parcours, ex æquo par id de bloc) ;
   - `find_state_transition(nm, from_state_id, to_state_id)` — RG073 ;
   - `check_anchor_for_type(nm, typ, anchor_block_id)` — RG072 : `initial` → bloc Début unique (RG068), `final` → bloc de type Fin, autres types → libre ;
   - `states_of_journey(nm, journey_id)` (dérivés des blocs d'ancrage, RG075) + `would_create_cycle(nm, from_state_id, to_state_id)` — RG074 : refus si la cible atteint la source dans un parcours contenant les deux blocs d'ancrage.
2. **Use cases états** : appliquer RG072 à la création et à la modification (`Create/UpdateRelationshipStateUseCase`).
3. **Use cases transitions d'état (FN040/SU013)** : `Create/Update/DeleteStateTransitionUseCase` — création dirigée source→cible + note, contrôles RG073 (paire ordonnée unique) + RG074 (pas de cycle) + états existants et distincts ; modification de la note ; suppression ; `set_modified`.
4. **Tests unitaires** (`tests/test_relations/`, `test_rgXXX_*`) : RG071, RG072 (initial→Début, final→Fin, autres libres), RG073, RG074 (cycle refusé, embranchement pivot/condition autorisé), FN040 happy paths.
5. **Vérifications** : `pyflakes src` clean, `QT_QPA_PLATFORM=offscreen pytest tests/ -q` 100 %, commit local, kanban → Review, journal de fiche.

## Journal

- 2026-12-07 : créée en To do puis passée en **Doing** (dépendance #TSK55 en Review). Décision actée : ancrage libre pour evolution/pivot/condition (specs RG072/SU011/FN034 FR/EN mises à jour).

- 2026-12-07 : **implémentation réalisée** — `RelationshipService` : `block_min_rank`/`ordered_anchor_block_ids` (FN034), `check_anchor_for_type` (RG072 : initial→Début, final→Fin, autres libres), `find_state_transition` (RG073), `states_of_journey` (RG075) + `would_create_cycle` (RG074, BFS par parcours) ; use cases états : RG072 appliqué à la création et à la revalidation du couple (type, ancrage) à la modification ; nouveaux use cases `Create/Update/DeleteStateTransitionUseCase` (FN040 : paire ordonnée unique RG073, refus de cycle RG074, note, set_modified) ; specs RG072/SU011/FN034 FR/EN mises à jour (point ouvert clos : ancrage libre evolution/pivot/condition) ; tests `test_rg072_*`, `test_rg073_*`, `test_rg074_*`, `test_fn034_ordered_anchor_block_ids`, `test_state_transition_usecases.py`. Vérifications : `pyflakes src` clean, `pytest tests/ -q` offscreen → **123 passed, 8 skipped** (offscreen Qt à valider sur le poste de dev, BLOCKERS.md). Passée en **Review**.
