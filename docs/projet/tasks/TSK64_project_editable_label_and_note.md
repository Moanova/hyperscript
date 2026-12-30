# TSK64 — Projet : libellé éditable + champ `note`

- **Statut** : To do (créée le 30-12-2026) ; dépend de #TSK08 (Done), #TSK59 (Review).
- **Origine** : retour de tests TSC (30-12-2026) — le nom du projet (champ `lb`) n'est pas éditable dans l'application.

## Demande

1. **Rendre le libellé du projet éditable** (nouvelle fonctionnalité : dialogue + entrée de menu, ex. `Files > Properties...` ou `Project > Properties...` — à caler avec `05_menu` FR/EN) ;
2. **Ajouter un champ `note` au modèle `Project`** (toutes les autres entités — Agent, Block, NarrativeMap, Relationship_state, … — en ont un ; `Project` n'en a pas, `data_model.py:392-400`).

## Analyse (30-12-2026)

- `Project.lb` est actuellement en lecture seule partout : titre de fenêtre (`main_window.py:441,477,601`), rendu Preview/export (`preview_service.py:140,337,358`), nom de fichier proposé en « Save as... », liste des projets récents (`user_state`).
- Le champ `note` de `Project` suivra le pattern des autres entités : `Optional[str] = None`, sérialisé dans `to_dict`/`from_dict` (`07_data_model` FR/EN à mettre à jour), affiché en infobulle là où le projet est présenté (Preview section a) et éditable dans le même dialogue que le libellé.

## Périmètre prévisionnel

- **Modèle** : `data_model.py` `Project` (+ `note`), `to_dict`/`from_dict` ; `07_data_model` FR/EN ; migration des fichiers existants (champ absent = `None`, rétrocompatible — à confirmer) ;
- **Use case** : `UpdateProjectUseCase` (lb non vide, note, `set_modified`) dans `usecases/project_management` ;
- **UI** : nouveau `ProjectDialog` (ou réutilisation du pattern `FormDialog`) + entrée de menu + handler `main_window.py` + rafraîchissement du titre de fenêtre, de la Preview et des projets récents après modification ;
- **Tests** : unitaires (modèle, sérialisation, use case) + offscreen (menu, dialogue mocké, titre de fenêtre) ;
- **Specs** : `07_data_model` FR/EN, `05_menu` FR/EN (nouvelle entrée), `03_features` (nouvelle FN ou révision FN005), RG010/RG016 (rétrocompatibilité du format), matrices `implementation`.

## Journal

- 2026-12-30 : **créée en To do** — demande et analyse enregistrées.
