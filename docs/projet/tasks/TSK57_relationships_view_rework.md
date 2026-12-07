# TSK57 — Vue « Relationships » refondue en graphe de cartes d'état

- **Statut** : Review (07-12-2026, après implémentation + tests) ; dépend de #TSK56 (Review 07-12-2026).
- **Origine** : macro-conception TSK54 (Done) — SU012/FN036 révisées, `04_interface` §6, `05_menu` (sous-menu `Project > Relations > Transitions`), FN032/FN034/FN040.

## À faire

1. **Nœud graphique** `StateNode` (`ui/nodes/state_node.py`) : carte 80×40, bordure `state_type_colors` (indexée sur `state_types`, via `theme.state_type_color`), label = type d'état, infobulle lb+note+ancre (RG054), **badge = libellé du bloc d'ancrage** (coin inférieur droit, style badge Journeys) — agents participants jamais en badge.
2. **Workspace** `RelationshipsWorkspace` (`ui/views/relationships_workspace.py`, sur `BaseGraphicsWorkspace`) : grille, snap à la libération, sélection unique (RG049), création de transition d'état port-à-port (signal `state_transition_created`, modèle écrit par MainWindow RG058), filtres (RG048/RG075 parcours via blocs d'ancrage ; RG077 agent dual via StateAgent) avec estompe + désactivation, menus contextuels (RG055), persistance layout (RG060 : `state_nodes`/`state_transition_connections` dans le fichier de layout de la carte).
3. **Dialogues** : `StateDialog` (FN034 : lb, type `state_types`, bloc d'ancrage ordonné par rang min, agents cochables, note, contenu), `StateSelectionDialog`, `StateTransitionDialog` (FN040 : source/cible/note), `StateTransitionSelectionDialog`.
4. **Câblage `main_window`** : workspace + `FiltersSidePanel` + `SidePanelSplitter` sur la page « Relationships » ; entrées `Project > Relations` dé-stubbées + sous-menu `Transitions` ; états de menu (états/transitions requis) ; handlers CRUD états et transitions d'état ; menu contextuel (carte d'état : actions Relations + « Voir dans la vue Journeys » FN032 ; grille vide : « New State » / « New Transition ») ; navigation croisée FN032 (Journeys→Relationships : focus des états ancrés au bloc sélectionné) ; sauvegarde du layout fusionnée dans le fichier de la carte.
5. **Tests** : offscreen `tests/test_relations/test_relationships_view_offscreen.py` (cartes/connexions, filtres, menu contextuel, création via menu) — à valider sur le poste de dev (sandbox sans libGL).
6. **Vérifications** : `pyflakes src` clean, `pytest tests/ -q` offscreen, commit local, kanban → Review, journal.

## Journal

- 2026-12-07 : créée en To do puis passée en **Doing** (dépendance #TSK56 en Review).

- 2026-12-07 : **implémentation réalisée** — `StateNode` (bordure `state_type_colors` via `theme.state_type_color`, badge = libellé du bloc d'ancrage), `RelationshipsWorkspace` (grille/snap/sélection unique, création transition d'état port-à-port par signal, filtres RG075/RG077 avec estompe, menus contextuels RG055, persistance `state_nodes`/`state_transition_connections` dans le layout de la carte) ; dialogues `StateDialog`/`StateSelectionDialog`/`StateTransitionDialog`/`StateTransitionSelectionDialog` ; câblage MainWindow (workspace + panneau + splitter, `Project > Relations` dé-stubbés + sous-menu `Transitions`, états de menu, handlers CRUD, menu contextuel avec « Voir dans la vue Journeys » FN032, navigation croisée Journeys→Relationships, sauvegarde layout fusionnée) ; `NodeLayout.node_type` généralisé, `WorkspaceLayout` étendu. Tests : `test_relationships_view_offscreen.py` (nouveau) + smoke test mis à jour. Commit `3d7e0c9`. Vérifications : `pyflakes src` clean, `pytest tests/ -q` offscreen → **123 passed, 9 skipped** (tests offscreen Qt à valider sur le poste de dev — BLOCKERS.md). Passée en **Review**.
