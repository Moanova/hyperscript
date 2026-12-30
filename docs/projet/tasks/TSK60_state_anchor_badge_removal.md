# TSK60 — Suppression du badge d'ancrage des cartes d'état (vue « Relationships »)

- **Statut** : To do (créée le 30-12-2026) ; dépend de #TSK57 (Review), #TSK59 (Review).
- **Origine** : questionnement TSC en séance de retours de tests (30-12-2026) sur la pertinence du badge d'ancrage implémenté en TSK57.

## Justification actée (TSC, 30-12-2026)

La création d'un état de relation **sans bloc de rattachement est impossible** (RG071 : `anchor_block_id` obligatoire, vérifié à la création et à la modification par `RelationshipService.check_anchor_for_type` ; RG076 : cascade de suppression des états si le bloc d'ancrage disparaît). Le badge est donc **toujours renseigné** et n'apporte aucune information : le bloc d'ancrage est déjà restitué dans **l'infobulle au survol** de la carte (ligne « Anchor: … », `StateNode.update_entity_data`). Supprimer le badge.

## Analyse documentaire (30-12-2026)

- Le badge a été acté en TSK54 (ajustements v1.1 puis v1.3, 04-12-2026) comme « bloc d'ancrage uniquement (**indicateur d'ancrage défini ou non**) » — formulation reprise dans la conception (`docs/conception/06_relationships_macro_design-FR.md:313`, « Badges ≠ agents ») et les specs SU012 (`01_user_stories-FR/EN.md`) / FN036 (`03_features-FR/EN.md:419`) / `04_interface` §6.
- Aucun document de travail ne couvrait le cas « ancrage toujours défini » : la justification « indicateur d'ancrage défini ou non » ne tient plus avec RG071 + RG076. La présente tâche acte la suppression.
- La navigation croisée FN032 (« Voir dans la vue Journeys ») et le filtre de parcours (dérivé du bloc d'ancrage, RG048/RG075) ne sont **pas** concernés : ils lisent le modèle, pas le badge.

## Périmètre de la suppression (code)

- `src/ui/nodes/state_node.py` : supprimer `_init_anchor_badge` (lignes 49–65), `_position_anchor_badge` (67–80), `refresh_anchor_badge` (83–94), l'appel `self._init_anchor_badge()` au constructeur (ligne 43), l'appel `self._position_anchor_badge()` dans `update_from_layout` (ligne 107), les constantes `BADGE_DIAMETER`/`BADGE_BG_COLOR`/`BADGE_BORDER_COLOR`/`BADGE_TEXT_COLOR` (35–38) et les attributs `anchor_badge`/`anchor_badge_text`/`_anchor_label`.
- `src/ui/views/relationships_workspace.py` : supprimer `refresh_anchor_badge` (lignes 350–357), `refresh_all_anchor_badges` (359–362) et l'appel dans `create_state_node` (ligne 346).
- `src/ui/main_window.py` : supprimer l'appel `self.relationships_workspace.refresh_anchor_badge(node)` dans `_edit_state` (ligne 1369).
- `tests/test_relations/test_relationships_view_offscreen.py` : retirer l'assert `node.anchor_badge.isVisible()` (ligne 86) et les références au badge.
- **À conserver** : la ligne « Anchor: … » de l'infobulle (`StateNode.update_entity_data`), les clés `badge_*_color` / `journeys_view_badge_diameter_px` de `config.json`/`theme.py` (partagées avec les badges de participation des blocs, `block_node.py`), le modèle `anchor_block_id`.

## Specs à mettre à jour (FR/EN)

- `01_user_stories` SU012, `03_features` FN036 (« badge = bloc d'ancrage » à retirer), `04_interface` §6, `docs/conception/06_relationships_macro_design` (note « Badges ≠ agents » à réviser), matrices `implementation-FR/EN.md` si la ligne mentionne le badge.

## Journal

- 2026-12-30 : **créée en To do** — analyse enregistrée (justification RG071/RG076 + infobulle existante), en attente de passage en Doing.
