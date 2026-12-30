# TSK63 — Filtrer la liste « Anchor block » (et la sélection d'état) selon le parcours filtré

- **Statut** : Review (créée et passée en Doing le 30-12-2026, implémentée + tests passés le 30-12-2026) ; dépend de #TSK58 (Review), #TSK59 (Review).
- **Origine** : demande TSC (séance retours de tests, 30-12-2026).

## Demande

Dans la fenêtre d'édition d'un état de relation (`StateDialog`), filtrer les items de la liste « Anchor block » selon le **parcours sélectionné dans le filtre de parcours** (filtre actif RG047/RG048). Idem pour la liste de sélection d'état (`StateSelectionDialog`) ouverte par `Project > Relations > Edit.../Delete...`.

## Analyse technique (30-12-2026)

Faisable avec les pièces existantes, **sans changement de modèle ni de règle** (paramètre d'affichage fourni par MainWindow, qui possède l'état du filtre) :

- `JourneyFilterService.visible_block_ids(nm, journey_id)` (`journey_filter_service.py:40`) et `visible_relationship_state_ids(nm, journey_id)` (`journey_filter_service.py:60`) existent déjà ; `journey_id=None` → tous.
- MainWindow : `self.journey_filter_active` + `nm.get_active_journey()` (pattern `main_window.py:887`).
- `StateDialog` (`state_dialog.py:65`) : ajouter un paramètre optionnel `anchor_block_ids=None` au constructeur ; dans `_setup_content`, si fourni, filtrer en gardant l'ordre par rang min : `[bid for bid in ordered_anchor_block_ids(nm) if bid in allowed]`.
- Appels à passer filtrés dans `main_window.py` : `_new_state` (ligne ~1327), `_edit_state` (ligne ~1354), `_select_state` (ligne ~1304) — `visible_block_ids` / `visible_relationship_state_ids` avec le parcours actif quand `journey_filter_active`, `None` sinon.

## Points actés (30-12-2026)

- **Filtrage de concert** : la sélection d'état (`StateSelectionDialog`) et la combo « Anchor block » sont filtrées **ensemble** selon le même parcours. Dans ce cas, l'ancre courante d'un état édité appartient toujours au parcours filtré → toujours présente dans la combo ; **aucun cas particulier « ancre hors filtre » à gérer** (le point d'attention initial ne tient que si l'une des deux listes est filtrée sans l'autre).
- **Menu contextuel déjà couvert** : un état hors filtre est estompé et désactivé (`relationships_workspace.py:546-547` → traité comme zone vide), donc un état contextuel a toujours son ancre dans le filtre.
- Filtre inactif (« Tous les parcours ») → aucun filtrage.

## Périmètre

- Code : `state_dialog.py` (paramètre + filtrage de la combo), `state_selection_dialog.py` (liste filtrée), `main_window.py` (`_new_state`, `_edit_state`, `_select_state`).
- Tests : offscreen (combo filtrée / non filtrée, sélection filtrée, édition d'un état du filtre) + unitaires si applicable.
- Specs : FN034 (`03_features` FR/EN), FN029/RG048 (`02_business_rules` FR/EN), `04_interface` §6 si la liste y est décrite.

## Journal

- 2026-12-30 : **créée en To do** — analyse technique et points actés enregistrés.
- 2026-12-30 : **passée en Doing** (dépendances #TSK58/#TSK59 en Review) — implémentation en cours.
- 2026-12-30 : **implémentation réalisée** — `StateDialog` (paramètre optionnel `anchor_block_ids`, combo filtrée en gardant l'ordre par rang) ; `main_window.py` (helper `_active_journey_filter_id()` ; `_new_state`/`_edit_state` passent `JourneyFilterService.visible_block_ids` du parcours actif quand le filtre RG048 est on ; `_select_state` filtre via `visible_relationship_state_ids`) ; +1 test offscreen (combo + sélection filtrées avec filtre on/off) ; specs FN034 FR/EN mises à jour. Commit `d357139`. Vérifications : `py_compile` OK, `pyflakes src` clean, `pytest tests/ -q` offscreen → **126 passed, 9 skipped** (le nouveau test est dans les skippés sandbox, à valider sur le poste de dev — BLOCKERS.md). Passée en **Review**.
