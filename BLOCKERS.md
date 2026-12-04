# BLOCKERS.md — Hyperscript

Blocages non résolus, renseignés en fin de séance (complément de `SESSIONS.md`).

## En cours

- **Tests offscreen Qt non exécutables dans le sandbox** (séance 14, 2026-12-04) : 9 tests skippés car pas de libGL dans le sandbox et `apt` requiert root. Aucun impact sur les 125 tests passés. **Action** : valider la suite complète (`QT_QPA_PLATFORM=offscreen .venv/bin/python -m pytest tests/ -q`) sur la machine de développement de TSC.
