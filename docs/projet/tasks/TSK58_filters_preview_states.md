# TSK58 — Filtres et restitution (états de relation dans la vue et l'aperçu)

- **Statut** : Review (07-12-2026, après implémentation + tests) ; dépend de #TSK57 (Review 07-12-2026).
- **Origine** : macro-conception TSK54 (Done) — FN029/RG048/RG075 (filtre de parcours), FN039/RG077 (filtre agent dual), FN033/FN013 (restitution des états ancrés au bloc dans Preview/export).

## À faire

1. Corriger la sémantique du filtre agent dans l'aperçu (RG077) : `PreviewService.build_preview_html` ne restreint plus les blocs par participation sous filtre agent, mais filtre les lignes « Relationships: » rendues via `AgentFilterService.visible_relationship_state_ids` (StateAgent), intersecté avec le filtre de parcours (RG064/RG075).
2. Corriger l'appel export (`build_export_journey_html`) : passage nommé `visible_state_ids=None, notes_as_title=True` (export non filtré).
3. Tests de validation croisée : filtre agent dans l'aperçu (sélectionne les états, pas les blocs), filtre de parcours (états ancrés hors parcours masqués), intersection RG064.
4. Vérifications : `pyflakes src` clean, `pytest tests/ -q` offscreen, commit local, kanban → Review.

## Journal

- 2026-12-07 : passée en **Doing** (dépendance #TSK57 en Review).

- 2026-12-07 : **implémentation réalisée** — `PreviewService` : le filtre agent de l'aperçu porte désormais sur les états de relation (RG077 via StateAgent) et non plus sur les blocs ; intersection avec le filtre de parcours (RG064) via `visible_relationship_state_ids` ; appel export corrigé (appel nommé, export non filtré). Tests : `test_agent_filter_selects_relationship_states_not_blocks_rg077`, `test_journey_filter_hides_states_anchored_outside_the_journey_rg075` (remplace l'ancien test RG063 sur les blocs). Vérifications : `pyflakes src` clean, `pytest tests/ -q` offscreen → **124 passed, 9 skipped** (offscreen Qt à valider sur le poste de dev — BLOCKERS.md). Passée en **Review**.
