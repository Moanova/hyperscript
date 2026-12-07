# TSK59 — Tests de validation du nouveau mécanisme + matrice de traçabilité

- **Statut** : Review (07-12-2026, après implémentation + tests) ; dépend de #TSK58 (Review 07-12-2026).
- **Origine** : macro-conception TSK54 (Done) — clôture de l'implémentation TSK55–TSK58 : couverture de tests RG071–RG077/FN034/FN036/FN037/FN040 et mise à jour de la matrice de traçabilité `docs/projet/implementation-FR.md` / `-EN.md`.

## À faire

1. Exécuter la suite complète en offscreen (`QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest tests/ -q`) + `pyflakes src` ; combler les éventuels trous de tests unitaires (unicité (état, agent) à la mise à jour, round-trip de sérialisation avec les trois nouvelles listes, etc.).
2. Mettre à jour `docs/projet/implementation-FR.md` et `-EN.md` : lignes « à refondre (TSK54) » remplacées par le statut réalisé (TSK55–TSK58) ; RG035/RG069/RG070 marquées supprimées (numéros conservés) ; lignes manquantes RG071–RG077, FN040, SU013 créées ; FN034/FN036/FN037, SU011/SU012, FN029/FN032/FN033/FN039/FN013 mises à jour avec pointeurs code/tests.
3. Vérifications : `py_compile`, `pyflakes src` clean, `pytest tests/ -q` offscreen, commit local, kanban → Review.

## Journal

- 2026-12-07 : passée en **Doing** (dépendance #TSK58 en Review).

- 2026-12-07 : **implémentation réalisée** — 2 tests unitaires ajoutés : `test_rg071_update_state_duplicate_agent_ids_deduplicated` (unicité (état, agent) à la mise à jour, RG071) et `test_project_save_load_roundtrip_with_state_lists` (round-trip save/load complet des trois nouvelles listes, RG061). Matrices `docs/projet/implementation-FR.md` / `-EN.md` mises à jour : en-tête TSK54 remplacé par la note de clôture, RG035/RG069/RG070 marquées `removed` (numéros conservés), lignes RG071–RG077 + FN040 + SU013 créées, FN034/FN036/FN037 ré-écrites, FN013/FN029/FN032/FN033/FN039 mises à jour, entrées menu `Projet › Relations` + sous-menu `Transitions` documentées, SU011/SU012 mises à jour. Vérifications : `pyflakes src` clean, `pytest tests/ -q` offscreen → **126 passed, 9 skipped** (offscreen Qt à valider sur le poste de dev — BLOCKERS.md). Passée en **Review**.
