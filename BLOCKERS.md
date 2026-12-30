# BLOCKERS.md — Hyperscript

Blocages non résolus, renseignés en fin de séance (complément de `SESSIONS.md`).

## En cours

- **Tests offscreen Qt non exécutables dans le sandbox** (séance 14, 2026-12-04 ; revu séances 15 et 16, 2026-12-30) : 9 tests skippés car pas de libGL dans le sandbox et `apt` requiert root. Aucun impact sur les 126 tests passés. Depuis la séance 16, +2 tests de régression du menu contextuel « Relationships » (commit `3e0dc31`) sont également concernés. **Action** : valider la suite complète (`QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest tests/ -q`) sur la machine de développement de TSC — requis pour passer TSK55–TSK59 de Review à Done et confirmer le correctif du menu contextuel.
