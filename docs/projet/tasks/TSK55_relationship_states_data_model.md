# TSK55 — Modèle de données v2 des états de relation

- **Statut** : Review (07-12-2026, après implémentation + tests) ; dépend de #TSK54 (Done 07-12-2026).
- **Origine** : macro-conception TSK54 (Done) — `docs/conception/06_relationships_macro_design-FR/EN.md` et `docs/specification/07_data_model-FR/EN.json` v0.2.0-alpha (entités retenues : `Relationship_state`, `State_transition`, `StateAgent` ; `Relationship` supprimée, migration des projets existants ignorée).
- **Périmètre** : refonte du modèle de données et de la persistance uniquement. Suite du découpage : services/use cases TSK56, vue « Relationships » TSK57, filtres/preview TSK58, tests de validation TSK59.
- **Contrainte** : `src/` reste importable et la suite de tests reste verte à chaque commit — adaptation minimale des consommateurs UI de `Relationship` si nécessaire (la refonte visuelle complète est TSK57 ; Preview désactivable provisoirement si besoin, décision TSK54).

## À faire

1. **`src/core/models/data_model.py`** :
   - supprimer la classe `Relationship`, la constante `RELATIONSHIP_KINDS` et la migration TSK53 dans `NarrativeMap.from_dict` (migration ignorée — décision TSK54) ;
   - ajouter `Relationship_state` (id, lb, typ, anchor_block_id, note, content, dates), `State_transition` (id, from_state_id, to_state_id, note, dates), `StateAgent` (id, state_id, agent_id, dates) avec `__post_init__` (ids entiers, `typ` ∈ `STATE_TYPES`) et `to_dict`/`from_dict` ;
   - `NarrativeMap` : remplacer la liste `relationship` par `relationship_state`, `state_transition`, `state_agent` (dans `to_dict`/`from_dict` et le docstring).
2. **`src/config/config.json`** : ajouter `state_types` (initial, evolution, pivot, condition, final — FN037) et `state_type_colors` (couleurs indexées sur `state_types`, `04_interface` §Thème) ; décider du sort de `relationship_types` (la liste des types d'état FN037 la remplace).
3. **Persistance** : `ProjectService` (sérialisation/désérialisation du projet) — aucune migration des anciens fichiers (décision TSK54).
4. **Services core Qt-free** consommateurs de `Relationship` (`relationship_service`, `participation_service`, `preview_service`, `journey_filter_service`, `agent_filter_service`, `transition_service`) + use cases `relationship_management` : adaptés au nouveau modèle pour rester importables et fonctionnels.
5. **UI** : adaptation minimale des composants référençant `Relationship` (`relationships_workspace`, `matrix_relationship_card`, `relationship_dialog`, `relationship_selection_dialog`, `main_window`, `filters_side_panel`) pour garder l'application lançable et les tests offscreen verts — sans refonte visuelle (TSK57).
6. **Tests unitaires du modèle** : validation de `typ` (hors `STATE_TYPES` → erreur), sérialisation round-trip JSON, `NarrativeMap` avec les trois nouvelles listes.
7. **Vérifications** : `py_compile` sur les fichiers modifiés, `pyflakes src` clean, `QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest tests/ -q`.

## Point ouvert reporté (TSK56)

- Ancrage des états de type evolution/pivot/condition (non initial/final) : règle encore « à préciser ultérieurement » (RG072, SU011, FN034) — à trancher dans les use cases.

## Journal

- 2026-12-07 : créée en To do puis passée en **Doing** (dépendance #TSK54 Done le même jour) — première tâche du découpage de l'implémentation du nouveau mécanisme de gestion des relations acté en 5 tâches (TSK55–TSK59).

- 2026-12-07 : **implémentation réalisée** — `Relationship`/`RELATIONSHIP_KINDS`/migration TSK53 supprimées ; `Relationship_state`/`State_transition`/`StateAgent` ajoutées dans `data_model.py` (+ exports `core/models/__init__.py`), `NarrativeMap` sur les trois nouvelles listes, clé legacy `relationship` ignorée au chargement ; `config.json` : `relationship_types`/`relationship_type_colors` et clés matrice supprimées, `state_types` + `state_type_colors` ajoutées ; `RelationshipService` réécrit (FN037 `state_types`, requêtes états/transitions/StateAgent, cascades RG076) ; filtres (RG075/RG077), `PreviewService` (FN033 révisée), cascades bloc/agent mises à jour ; use cases CRUD état réécrits ; UI matrice supprimée (workspace, cartes, dialogues, entrées de menu stubbées, onglet « Relationships » vide provisoirement jusqu'à TSK57), panneau de filtres sans liste de blocs ; tests réécrits/adaptés. Commit `286907c`. Vérifications : `pyflakes src` clean, `QT_QPA_PLATFORM=offscreen pytest tests/ -q` → **111 passed, 8 skipped** (tests offscreen Qt non exécutables dans le sandbox — à valider sur le poste de dev, voir BLOCKERS.md). Passée en **Review**.
