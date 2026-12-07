# Hyperscript ::: Matrice de traçabilité de l'implémentation


- **Date de dernière modification** : 07-12-2026
- **Description** : état et localisation de l'implémentation des règles de gestion (RG), des fonctionnalités (FN), des entrées du menu général et des scenarii d'utilisation (SU) dans la base de code.


## Conventions

- **Statuts** : `not-started` (spécifié, aucun code) ; `stub` (entrée de menu stubbée, action vide) ; `greyed-MVP` (présente mais grisée en MVP) ; `partial` (implémentation partielle) ; `implemented` (implémenté, test passant) ; `post-MVP` (hors périmètre MVP).
- **Liens bidirectionnels** : chaque RG/FN implémentée porte son identifiant en commentaire dans le code (`# RG040: …`, `# FN023: …` — pratique planoscript) ; tests unitaires nommés `test_rgXXX_*.py` ; tests d'application `test_fnXXX_*.py` (pywinauto, skippés sans session GUI), spécifiés par leur ID `T-xxx` dans `tests/SPECIFICATION.md`.
- Cette matrice est l'index lisible de ces liens ; les identifiants (RG/FN/SU/T) sont des ancres stables, vérifiables par grep dans `src/` et `tests/`.
- **Mise à jour** : à chaque passage de tâche kanban en Review puis Done ; une ligne ne passe `implemented` que si le commentaire d'ID est présent dans le code et que le test associé existe et passe.
- **TSK54** : refonte du mécanisme de gestion des relations réalisée en TSK55–TSK58 (07-12-2026) — RG035/RG069/RG070 supprimées (numéros conservés), RG071–RG077 + FN040 + SU013 implémentées, entrées « Projet › Relations » ré-implémentées (états de relation + sous-menu « Transitions ») ; specs à jour dans `01_user_stories`, `02_business_rules`, `03_features`, `04_interface`, `05_menu`, `07_data_model`.
- **État initial** (phase spécifications, aucun code) : toutes les lignes sont `not-started`, sauf les entrées grisées en MVP (`greyed-MVP`) signalées dans `05_menu` et `03_features`.

---

## A. Règles de gestion (`02_business_rules-*.md`)


### 1. Gestion du projet et cycle de vie

| RG | Résumé | Statut | Code (fichier · symbole) | Test unitaire | Notes |
| --- | --- | --- | --- | --- | --- |
| RG001 | Un projet est un document local (format JSON) contenant ses métadonnées, ses… | not-started | — | — | — |
| RG002 | Un seul projet peut être ouvert dans l'application à tout moment. | not-started | — | — | — |
| RG003 | Un projet nouvellement créé est un projet non enregistré : il existe en mémoire… | implemented | src/core/services/project_service.py · ProjectService.create_project | tests/test_project/test_project_service.py | projet non enregistré (pas de fichier associé) |
| RG004 | Chaque projet possède un identifiant stable, un nom, une date de création, une… | not-started | — | — | — |
| RG005 | Les projets enregistrés ou ouverts avec succès sont ajoutés à la liste des… | not-started | — | — | — |
| RG006 | La commande « Save » n'est active que si le projet ouvert est modifié ; « Save… | not-started | — | — | — |
| RG007 | Lorsqu'aucun projet n'est ouvert, les entrées des menus Files (Close, Save,… | not-started | — | — | — |
| RG008 | À l'ouverture ou à la création d'un projet, les entrées des menus Files (Close,… | not-started | — | — | — |
| RG009 | L'ouverture d'un projet ne remplace le projet courant qu'après lecture et… | implemented | src/core/services/project_service.py · load_project | tests/test_project/test_project_service.py | fichier invalide/incompatible : projet courant inchangé |
| RG010 | L'application n'ouvre un projet que si sa version de format est supportée ;… | implemented | src/core/services/project_service.py · load_project (format_version) | tests/test_project/test_project_service.py | — |
| RG011 | Une sauvegarde ne remplace le fichier existant qu'après écriture complète et… | not-started | — | — | — |
| RG012 | « Save as... » crée ou remplace un fichier à l'emplacement choisi (avec… | not-started | — | — | — |
| RG013 | Un nouveau projet est nommé « Nouveau projet » et contient une carte narrative… | implemented | project_service.py · create_project + usecases/project_management/create_project_usecase.py | tests/test_project/test_project_service.py | — |
| RG014 | Un projet contient toujours au moins une carte narrative (en MVP : exactement… | not-started | — | — | — |
| RG015 | Une seule instance de l'application peut tourner à la fois ; si une instance… | not-started | — | — | — |
| RG016 | Aucun projet planoscript existant n'est migré : les fichiers planoscript sont… | implemented | project_service.py · load_project (rejet si format_version absent) | tests/test_project/test_project_service.py | fichiers planoscript = incompatibles |
| RG017 | L'export sur fichier est hors périmètre MVP (seul l'aperçu in-app, vue « Export… | not-started | — | — | — |

### 2. Structure de la carte narrative

| RG | Résumé | Statut | Code (fichier · symbole) | Test unitaire | Notes |
| --- | --- | --- | --- | --- | --- |
| RG018 | Chaque carte narrative possède un identifiant stable. | not-started | — | — | — |
| RG019 | Chaque bloc, transition, participation, relation, parcours et rattachement d'un… | not-started | — | — | — |
| RG020 | Les libellés des blocs, transitions, participations, relations, parcours et… | not-started | — | — | — |
| RG021 | Une carte narrative contient toujours au moins un parcours. | not-started | — | — | — |
| RG022 | La suppression d'une carte narrative est irréversible et entraîne la… | not-started | — | — | — |
| RG023 | La suppression d'un bloc entraîne la suppression en cascade de ses transitions,… | implemented | core/services/transition_service.py (delete_block_cascade) | tests/test_transitions/test_transition_service.py | cascade testée |
| RG024 | La suppression du dernier parcours d'une carte est impossible. | implemented | usecases/journey_management/delete_journey_usecase.py | tests/test_journeys/test_journey_usecases.py | dernier parcours refusé (message UI) |
| RG025 | Chaque carte narrative possède un et un seul bloc Début, créé automatiquement à… | implemented | usecases/project_management/create_project_usecase.py; usecases/view_management/ (delete/duplicate) | tests/test_project/test_project_service.py; tests/test_blocks/test_block_usecases.py | Start jamais supprimable ni duplicable |
| RG026 | Un bloc Fin ne peut recevoir aucune transition sortante (degré sortant 0). En… | implemented | core/services/transition_service.py (matrice : Fin → aucune cible) | tests/test_transitions/test_transition_service.py | via la matrice RG028 |
| RG027 | Un bloc peut avoir plusieurs transitions entrantes et plusieurs transitions… | implemented | core/services/transition_service.py | tests/test_transitions/test_transition_service.py | 0..n dans les limites de la matrice RG028 |
| RG028 | Le chaînage est contraint par la matrice des types de blocs autorisés (Début→Scène/Pivot ; Scène→Scène/Pivot/Fin ; Pivot→Condition ; Condition→Scène/Fin ; Fin→aucune), cycles… | implemented | core/services/transition_service.py (ALLOWED_TARGET_TYPES) | tests/test_transitions/test_transition_service.py | matrice actée séance 03 ; cycles autorisés ; unicité paire ordonnée |
| RG029 | Le type d'un bloc est choisi à sa création et immuable ensuite. | implemented | core/models/data_model.py (Block.__post_init__); usecases/view_management/update_block_usecase.py | tests/test_blocks/test_block_usecases.py | type non modifiable à l'édition |
| RG030 | Un bloc Pivot : entrantes depuis Début/Scène uniquement, sortantes vers Condition… | implemented | core/services/transition_service.py (matrice) | tests/test_transitions/test_transition_service.py | révisée séance 03 : promotion Scène→Pivot supprimée |
| RG031 | Un bloc Condition : entrantes depuis Pivot uniquement, sortantes vers Scène/Fin… | implemented | core/services/transition_service.py (matrice); core/models/data_model.py (condition) | tests/test_transitions/; tests/test_blocks/ | révisée séance 03 : ET non exprimable, OU conservé |
| RG032 | Il ne peut exister qu'une seule participation par couple (bloc, agent). | implemented | core/services/participation_service.py (find_participation) ; usecases/participation_management/associate_participation_usecase.py | tests/test_agents/test_participation_usecases.py | association idempotente |
| RG033 | La suppression d'un agent entraîne la suppression en cascade de toutes ses… | implemented | core/services/participation_service.py (cascade_delete_agent) ; usecases/agent_management/delete_agent_usecase.py | tests/test_agents/test_agent_usecases.py | comptages retournés pour le message d'information UI |
| RG034 | La suppression d'un parcours réaffecte au parcours par défaut les rattachements… | implemented | usecases/journey_management/delete_journey_usecase.py | tests/test_journeys/test_journey_usecases.py | réaffectation au parcours par défaut (aucun bloc orphelin) |
| RG035 | Une relation est binaire (exactement deux agents distincts — paire non ordonnée), non dirigée et typée (TSK25), et ancrée… | **removed** — supprimée (refonte TSK54, numéro conservé) | — | — | relation agent×agent binaire remplacée par les chaînes d'états de relation (RG071–RG076) ; code, UI matrice et tests retirés sans shim — TSK55–TSK56 (07-12-2026) |
| RG071 | Un état de relation est typé (liste `state_types` de la configuration : initial, evolution, pivot, condition, final) et ancré à un unique bloc narratif ; 0..n agents y participent avec unicité du couple (état, agent) ; une relation est la chaîne de ses états (RG073) | implemented | core/models/data_model.py (Relationship_state, StateAgent, STATE_TYPES) ; core/services/relationship_service.py (validate_state_type, agents_of_state) ; usecases/relationship_management/ (create/update_relationship_state_usecase) | tests/test_relations/test_relationship_service.py ; tests/test_relations/test_relationship_usecases.py (test_rg071_*) | TSK55–TSK56 (07-12-2026) |
| RG072 | Ancrage selon le type : état initial → bloc Début unique de la carte (RG068), final → bloc Fin, evolution/pivot/condition → ancrage libre (acté 07-12-2026) ; appliqué à la création et à la modification | implemented | core/services/relationship_service.py (check_anchor_for_type, get_start_block) ; usecases/relationship_management/ (create/update state) | tests/test_relations/test_relationship_service.py (test_rg072_*) ; tests/test_relations/test_relationship_usecases.py (test_rg072_*) | TSK56 ; ancrage libre pour evolution/pivot/condition acté 07-12-2026 (specs RG072 mises à jour) |
| RG073 | Une transition entre états de relation est dirigée (état source → état cible) et porte une note ; une seule transition par paire ordonnée (source, cible) ; la suppression d'un état cascade sur ses transitions (RG076) | implemented | core/models/data_model.py (State_transition) ; core/services/relationship_service.py (find_state_transition) ; usecases/relationship_management/ (create/update/delete_state_transition_usecase) | tests/test_relations/test_state_transition_usecases.py (test_rg073_*) ; tests/test_relations/test_relationship_service.py (test_rg073_find_state_transition_ordered_pair) | TSK56 (07-12-2026) |
| RG076 | Suppressions en cascade (complément RG023/RG033) : état → ses transitions d'état + liens StateAgent ; bloc → états ancrés ; agent → liens StateAgent | implemented | core/services/relationship_service.py (remove_state_cascade, remove_block_states_cascade, remove_agent_state_links) ; core/services/participation_service.py (cascade_delete_agent) ; core/services/transition_service.py (delete_block_cascade) ; usecases/relationship_management/delete_relationship_state_usecase.py | tests/test_relations/test_relationship_usecases.py (test_fn034_delete_state_cascades) ; tests/test_relations/test_relationship_service.py (test_state_agent_links_and_cascades) ; tests/test_transitions/ ; tests/test_agents/ | TSK55–TSK56 (07-12-2026) |

### 3. Logique des parcours et appartenance

| RG | Résumé | Statut | Code (fichier · symbole) | Test unitaire | Notes |
| --- | --- | --- | --- | --- | --- |
| RG037 | À la création d'une carte narrative, un parcours par défaut est automatiquement… | implemented | usecases/project_management/create_project_usecase.py | tests/test_project/test_project_service.py | parcours par défaut créé et activé |
| RG038 | La copie d'un parcours ne modifie pas le parcours activé quanf le filtre de… | **removed** (TSK39 séance 12, 1.9) | — | — |
| RG039 | Il existe toujours un parcours par défaut, et un seul ; si le parcours par… | implemented | core/services/journey_service.py; delete/set_default use cases | tests/test_journeys/test_journey_usecases.py | un seul default ; repli default/actif à la suppression ; **TSK53 séance 14 : actif = état de session non persisté (null dans le fichier), remis au défaut quand « Tous les parcours » est recoché** |
| RG040 | Aucun bloc orphelin : tout bloc appartient à au moins un parcours ; à sa… | implemented | core/services/journey_service.py (attach_new_block); create/duplicate block use cases | tests/test_blocks/test_block_usecases.py | parcours actif si filtre activé, défaut sinon |
| RG041 | L'appartenance à un parcours est dérivée et jamais stockée : une transition… | implemented | core/services/journey_filter_service.py; core/services/journey_sequence_service.py | tests/test_journeys/test_journey_filter_service.py; test_journey_sequence_service.py | appartenance dérivée (jamais stockée) |
| RG042 | Les parcours auxquels un bloc est rattaché se modifient via la liste des… | not-started | — | — | — |
| RG043 | La copie d'un parcours reprend les rattachements de ses blocs. | **removed** (TSK39 séance 12, 1.9) | — | — |
| RG044 | La séquence de lecture d'un parcours est calculée en profondeur depuis le bloc… | implemented | core/services/journey_sequence_service.py | tests/test_journeys/test_journey_sequence_service.py | DFS depuis Start, branches par id de transition croissant, cycles mémoïsés, repli déterministe |
| RG074 | Le graphe des états peut comporter des embranchements aux états pivot/condition, mais la séquence d'états d'un parcours donné est linéaire et sans cycle : une transition créant un cycle dans un parcours est refusée | implemented | core/services/relationship_service.py (would_create_cycle, states_of_journey) ; usecases/relationship_management/create_state_transition_usecase.py | tests/test_relations/test_state_transition_usecases.py (test_rg074_cycle_refused) ; tests/test_relations/test_relationship_service.py (test_rg074_would_create_cycle) | TSK56 (07-12-2026) |
| RG075 | Appartenance aux parcours dérivée et jamais stockée : un état appartient à un parcours ssi son bloc d'ancrage y appartient ; une transition d'état ssi les blocs d'ancrage de ses deux états y appartiennent | implemented | core/services/relationship_service.py (states_of_journey) ; core/services/journey_filter_service.py (visible_relationship_state_ids, visible_state_transition_ids) ; core/services/preview_service.py | tests/test_journeys/test_journey_filter_service.py ; tests/test_preview/test_preview_service.py (test_journey_filter_hides_states_anchored_outside_the_journey_rg075) ; tests/test_relations/test_relationships_view_offscreen.py | TSK55–TSK56, TSK58 (07-12-2026) |

### 4. Visualisation et interaction

| RG | Résumé | Statut | Code (fichier · symbole) | Test unitaire | Notes |
| --- | --- | --- | --- | --- | --- |
| RG045 | La position (x, y) de chaque bloc est conservée dans les métadonnées graphiques… | not-started | — | — | — |
| RG046 | Les blocs s'alignent sur la grille à la création et à la libération des déplacements (position libre pendant le drag — TSK24) | implemented | core/services/layout_service.py (snap_to_grid); ui/nodes/base_node.py (itemChange : position libre + limites scène, aucun snap en drag ; mouseReleaseEvent : snap grille + clamp → setPos) | tests/test_journeys/test_block_drag_offscreen.py | test offscreen à valider sur poste de dev (libGL absent dans le sandbox) |
| RG047 | La modification du niveau de zoom, de la position des barres de défilement ou… | implemented | config.json (filter_opacity) ; ui/main_window.py (filtres off par défaut, non persistés) | tests/test_journeys/test_journeys_filters_panel_offscreen.py | filtres + actif non persistés, non modifiants ; **TSK53 séance 14 : `active_journey_id` non persisté + rebasculement au défaut sur « Tous les parcours »** |
| RG048 | Le filtre de parcours affiche soit tous les parcours, soit un seul, dans les vues de la carte narrative (pas la vue « Agents »)… | partial | core/services/journey_filter_service.py; ui/views/journeys_workspace.py; ui/main_window.py | tests/test_journeys/test_journey_filter_service.py | service testé (opacité config journey_filter_opacity) ; rendu visuel (opacité 0.25 + désactivation) à valider offscreen |
| RG049 | Dans un espace de travail, un seul élément est sélectionné à la fois ; la… | partial | ui/views/journeys_workspace.py (_select_item_only, _clear_all_selections) | — | test offscreen à valider |
| RG050 | Un bloc ne peut pas être créé à des coordonnées chevauchant celles d'un bloc… | partial | core/services/layout_service.py (find_non_overlapping_position); ui/views/journeys_workspace.py (next_free_position) | — | test offscreen à valider |
| RG051 | Lorsqu'un bloc déplacé dépasse la partie visible de l'espace de travail, le… | not-started | — | — | — |
| RG052 | Le tracé d'une transition ne doit jamais chevaucher un bloc qui n'en est ni la… | not-started | — | — | — |
| RG053 | La zone cliquable d'un élément graphique (bloc, transition) est définie par sa… | partial | ui/nodes/base_node.py; ui/nodes/connection.py (shape()/boundingRect élargis) | — | test offscreen à valider |
| RG054 | Les notes des blocs et des transitions s'affichent en infobulle dès le survol,… | partial | ui/nodes/base_node.py; ui/nodes/connection.py (hoverEnterEvent → QToolTip.showText immédiat) | — | test offscreen à valider |
| RG055 | À l'ouverture d'un menu contextuel, l'élément situé sous le curseur est d'abord… | partial | ui/views/journeys_workspace.py; ui/main_window.py (_show_workspace_context_menu construit depuis les QAction du menu général) | — | test offscreen à valider |
| RG056 | Le focus de navigation croisée entre les vues (y compris la vue « Relations ») est un état visuel temporaire, non persisté | implemented | ui/views/journeys_workspace.py (focus_block, signal selection_changed) ; ui/views/relationships_workspace.py ; ui/main_window.py (_view_relationship_anchor_in_journeys, _on_tab_changed) | tests/test_relations/test_relationships_workspace_offscreen.py | TSK27 ; « View in Journeys view » au menu contextuel cellule |
| RG077 | Filtre agent dual selon la vue : vue « Journeys » = participations ; vues « Relationships » et « Preview » = agents associés aux états de relation (StateAgent) — dans l'aperçu, seules les lignes « Relationships: » sont filtrées, pas les blocs | implemented | core/services/agent_filter_service.py (visible_relationship_state_ids) ; core/services/preview_service.py ; ui/views/relationships_workspace.py ; ui/main_window.py (_set_agent_filter) | tests/test_agents/test_agent_filter_service.py ; tests/test_preview/test_preview_service.py (test_agent_filter_selects_relationship_states_not_blocks_rg077) ; tests/test_relations/test_relationships_view_offscreen.py (test_agent_filter_dims_states_without_the_agent) | TSK58 (07-12-2026) ; intersection avec le filtre de parcours RG064 |

### 5. Architecture technique et modèle de données

| RG | Résumé | Statut | Code (fichier · symbole) | Test unitaire | Notes |
| --- | --- | --- | --- | --- | --- |
| RG057 | Les agents appartiennent au projet, et non à la carte narrative. | not-started | — | — | — |
| RG058 | L'interface ne modifie jamais directement le modèle métier : toute modification… | implemented | architecture : UI → signaux → use cases/services (aucune écriture du modèle dans ui/) | — | vérifié par grep (pas de mutation du modèle dans src/ui/) |
| RG059 | Aucune valeur n'est codée en dur dans l'interface : dimensions, couleurs,… | not-started | — | — | — |
| RG060 | Les métadonnées de représentation graphique (positions des blocs, ordre des… | partial | core/services/layout_service.py; ui/main_window.py (_do_save / _init_workspace) | — | persistance câblée au save/load ; roundtrip layout à valider |
| RG061 | Le projet est enregistré dans un fichier unique structuré (JSON) contenant les… | implemented | project_service.py · save_project/load_project (JSON unique) | tests/test_project/test_project_service.py | fichier layouts séparé géré par LayoutService (RG060) |
| RG062 | L'auteur peut à tout moment désigner l'un des parcours de la carte comme… | implemented | usecases/journey_management/set_default_journey_usecase.py; ui/dialogs/journey_selection_dialog.py | tests/test_journeys/test_journey_usecases.py | désignation remplace le défaut, actif inchangé |
| RG063 | Filtre agent dans les vues de la carte ; non appliqué à la vue « Agents » ; désactivé par défaut, non persisté,… | implemented | core/services/agent_filter_service.py; ui/views/journeys_workspace.py (_item_in_filter, apply_filters, set_agent_filter); ui/main_window.py (Display › Agent, _rebuild_agent_menu, _set_agent_filter) | tests/test_agents/test_agent_filter_service.py | rendu visuel (opacité + désactivation) à valider offscreen |
| RG064 | Filtre de parcours + filtre agent actifs ensemble : intersection des deux filtres | implemented | ui/views/journeys_workspace.py (_item_in_filter : ET des deux filtres) | tests/test_agents/test_agent_filter_service.py (intersection RG064) | — |
| RG065 | Vue « Agents » : même fond sombre que « Journeys », points purement décoratifs ; cartes déplaçables librement en 2D pendant le drag (pas de couloir, pas de snap en cours de drag) ; à la libération, snap sur la cellule la plus proche d'une grille invisible (config agents_view_cell_* ancrée sur l'origine scène, cellule libre la plus proche si occupée) ; snap aussi à la création et au chargement ; à la création, première cellule libre à droite de la boîte englobante des cartes existantes (TSK22) ; au dépôt, cellule contrainte à la boîte englobante des autres cartes + 1 cellule (TSK23, carte unique = libre) | implemented | ui/views/agents_workspace.py (drawBackground : points visibles, config agents_view_dot_* ; next_free_card_position : ancre boîte englobante + snap cellule + cellule libre, repli cellule défaut ; create_agent_card) ; ui/nodes/agent_card.py (itemChange : accumulation _free_pos, limites scène, aucun snap en drag ; mouseReleaseEvent : _cell_snap_target → bornes scène ∩ boîte des autres cartes + 1 cellule, puis cellule libre la plus proche → setPos) ; core/services/layout_service.py (snap_to_grid, find_nearest_free_position) ; config agents_view_cell_width/height | tests/test_agents/test_agents_workspace_offscreen.py (drag diagonal libre, snap à la libération, cellule occupée, placement initial en ligne, nouvelle carte à côté du groupe déplacé, workspace vide, drag lointain ramené dans l'anneau TSK23, carte unique libre) ; tests/test_agents/test_project_layout.py (snap_to_grid cellule, find_nearest_free_position) | rendu visuel offscreen à valider |
| RG066 | Carte agent dans la vue « Agents » : plus grande qu'un bloc, sans ports, libellé + type, sélection unique, note en infobulle ; pas de badge de comptage | implemented | ui/nodes/agent_card.py AgentCardItem (agents_view_card_width/height, sans ports ni badge, shape() RG053, sélection unique RG049, infobulle immédiate RG054) ; ui/views/agents_workspace.py (_select_item_only) | — | rendu visuel offscreen à valider |
| RG067 | Positions des cartes agent persistées au niveau projet dans les métadonnées graphiques (fichier layout projet), restaurées à la réouverture ; sans valeur métier | implemented | core/models/view_model.py (AgentCardLayout, ProjectLayout) ; core/services/layout_service.py (save/load_project_layout → layouts/project.json) ; ui/views/agents_workspace.py (collect_project_layout, populate_agents) ; ui/main_window.py (_do_save, _init_workspace) | tests/test_agents/test_project_layout.py | — |

| RG068 | Le bloc Début appartient à tous les parcours de la carte, rattachement non modifiable par l'auteur (auto à la création d'un parcours, liste désactivée dans le dialogue d'édition, non concerné par RG034) | implemented | core/services/journey_service.py (set_block_attachments : garde RG068) ; usecases/journey_management/create_journey_usecase.py (rattachement auto du Start + recompute RG044) ; ui/dialogs/block_dialog.py (liste désactivée pour le Start) | tests/test_journeys/test_journey_usecases.py (test_rg068_*) | actée séance 06 ; TSK26 (Done 19-11-2026) |
| RG069 | Vue « Relationships » : matrice agent×agent, cellule = état dérivé de la paire au bloc sélectionné… | **removed** — supprimée (refonte TSK54, numéro conservé) | — | — | matrice supprimée (TSK55) ; la vue devient un graphe de cartes d'état (TSK57, FN036) ; l'appartenance aux parcours est dérivée de l'ancrage (RG075) |
| RG070 | Ordre des axes de la matrice « Relationships »… | **removed** — supprimée (refonte TSK54, numéro conservé) | — | — | ordre d'axes supprimé avec la matrice (TSK55) ; positions des cartes d'état persistées via le layout (RG060) |

## B. Fonctionnalités (`03_features-*.md`)


### Hyperscript ::: Fonctionnalités

| FN | Titre | Statut | Point d'entrée UI (menu) | Use case / service | Modèle | Test appli (T-xxx) | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |

### Application

| FN | Titre | Statut | Point d'entrée UI (menu) | Use case / service | Modèle | Test appli (T-xxx) | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN001 | Lancer l'application | partial | — | src/main.py (garde single-instance) + ui/main_window.py (écran d'accueil) | — | — (test appli T-xxx à venir) | test GUI à valider sur poste de dev |
| FN002 | Quitter l'application | partial | Files › Quit | ui/main_window.py · _handle_quit/closeEvent + QuitApplicationUseCase | — | tests/test_project/test_file_usecases.py (logique) | — |
| FN003 | Afficher l'historique des changements | partial | About › Change Log | ui/dialogs/change_log_dialog.py + core/services/change_log_service.py | — | — | menu About › Change Log câblé |
| FN004 | Afficher l'information « à propos » | partial | About › About Hyperscript | ui/dialogs/about_dialog.py + core/services/about_service.py | — | — | menu About › About Hyperscript câblé |

### Projet

| FN | Titre | Statut | Point d'entrée UI (menu) | Use case / service | Modèle | Test appli (T-xxx) | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN005 | Créer un nouveau projet | implemented | Files › New Project... | usecases/project_management/create_project_usecase.py + main_window.py · _create_project | — | tests/test_project/test_project_service.py | — |
| FN006 | Ouvrir un projet | partial | Files › Open... | main_window.py · _open_project + LoadProjectUseCase | — | tests/test_project/test_file_usecases.py | boîte de dialogue fichier câblée |
| FN007 | Ouvrir un projet récent | greyed-MVP | Files › Recent Projects | — | — | — | — |
| FN008 | Enregistrer le projet | partial | Files › Save | main_window.py · _save_project/_do_save + SaveProjectUseCase | — | tests/test_project/test_file_usecases.py | — |
| FN009 | Enregistrer le projet sous... | partial | Files › Save as... | main_window.py · _save_project_as | — | tests/test_project/test_file_usecases.py | — |
| FN010 | Fermer le projet | partial | Files › Close | main_window.py · _close_project + ProjectService.close_project | — | tests/test_project/test_file_usecases.py | — |
| FN011 | Modifier le libellé du projet | not-started | — | — | — | — | — |

### Carte narrative

| FN | Titre | Statut | Point d'entrée UI (menu) | Use case / service | Modèle | Test appli (T-xxx) | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN012 | Renommer la carte narrative | not-started | — | — | — | — | — |
| FN013 | Exporter la carte narrative en document de lecture (HTML autonome : fichiers écrits directement dans le dossier choisi — index.html + pages + agents.html + style.css ; TSK39 5.3 séance 14) | implemented | Files › Export Project... (TSK42 séance 12) ; « Export Map... » reste grisée | usecases/file_management/export_project_usecase.py ; core/services/preview_service.py (build_export_*_html, EXPORT_CSS) ; ui/main_window.py (_export_project) | — | tests/test_project/test_export_project_usecase.py ; tests/test_tsk42/ | TSK42 ; **TSK53 séance 14 : état `typ (kind)` affiché ; **TSK58 (07-12-2026) : lignes « Relationships: » = états ancrés au bloc (RG075), filtre agent sur les états (RG077)** |

### Blocs narratifs

| FN | Titre | Statut | Point d'entrée UI (menu) | Use case / service | Modèle | Test appli (T-xxx) | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN014 | Créer un bloc narratif | implemented | Project › Blocks › New | usecases/view_management/create_block_usecase.py; ui/main_window.py (_create_new_block) | — | — | tests/test_blocks/test_block_usecases.py |
| FN015 | Modifier les attributs d'un bloc | implemented | Project › Blocks › Edit... | usecases/view_management/update_block_usecase.py; ui/dialogs/block_dialog.py | — | — | tests/test_blocks/test_block_usecases.py |
| FN016 | Dupliquer un bloc | implemented | — | usecases/view_management/duplicate_block_usecase.py; ui/main_window.py | — | — | tests/test_blocks/test_block_usecases.py |
| FN017 | Déplacer un bloc | partial | — | ui/nodes/base_node.py (mouseReleaseEvent : snap à la libération RG046 ; itemChange : position libre); ui/main_window.py (_on_workspace_modified) | — | — | test offscreen à valider |
| FN018 | Supprimer un bloc | implemented | Project › Blocks › Delete... | usecases/view_management/delete_block_usecase.py; ui/main_window.py | — | — | tests/test_blocks/test_block_usecases.py |
| FN019 | Gérer le rattachement d'un bloc aux parcours | implemented | — | usecases/view_management/update_block_usecase.py (journey_ids); ui/dialogs/block_dialog.py | — | — | tests/test_blocks/test_block_usecases.py |

### Transitions

| FN | Titre | Statut | Point d'entrée UI (menu) | Use case / service | Modèle | Test appli (T-xxx) | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN020 | Créer une transition | implemented | Project › Transitions › New | usecases/view_management/create_transition_usecase.py; ui/views/journeys_workspace.py (tracé); ui/main_window.py | — | — | tests/test_transitions/ |
| FN021 | Annoter et modifier une transition | implemented | Project › Transitions › Edit... | usecases/view_management/update_transition_usecase.py; ui/dialogs/transition_dialog.py | — | — | tests/test_transitions/test_transition_usecases.py |
| FN022 | Supprimer une transition | implemented | Project › Transitions › Delete... | usecases/view_management/delete_transition_usecase.py; ui/main_window.py | — | — | tests/test_transitions/test_transition_usecases.py |

### Parcours

| FN | Titre | Statut | Point d'entrée UI (menu) | Use case / service | Modèle | Test appli (T-xxx) | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN023 | Créer un parcours | implemented | Project › Journeys › New | usecases/journey_management/create_journey_usecase.py | — | — | tests/test_journeys/test_journey_usecases.py |
| FN024 | Renommer et décrire un parcours | implemented | — | usecases/journey_management/update_journey_usecase.py; ui/dialogs/journey_dialog.py | — | — | tests/test_journeys/test_journey_usecases.py |
| FN025 | Dupliquer un parcours | **removed** (TSK39 séance 12, 1.9) | — | — (use case supprimé) | — | — | — |
| FN026 | Activer un parcours | implemented | — | usecases/journey_management/activate_journey_usecase.py; ui/main_window.py (_activate_journey, Display > Journey) | — | — | tests/test_journeys/test_journey_usecases.py ; tests/test_relations/test_tsk53_relationship_states.py | **TSK53 séance 14 : recoché « All journeys » → actif remis au défaut sans set_modified** |
| FN027 | Supprimer un parcours | implemented | — | usecases/journey_management/delete_journey_usecase.py | — | — | tests/test_journeys/test_journey_usecases.py |
| FN038 | Définir le parcours par défaut | not-started | Project › Journeys › Set as Default... | — | — | — | — |
| FN039 | Filtrer l'affichage par agent | implemented | Affichage › Agent | core/services/agent_filter_service.py (visible_relationship_state_ids — RG077) ; core/services/preview_service.py ; ui/views/journeys_workspace.py + ui/views/relationships_workspace.py ; ui/main_window.py (_rebuild_agent_menu, _set_agent_filter) | — | — | tests/test_agents/test_agent_filter_service.py ; tests/test_preview/test_preview_service.py (RG077) ; rendu visuel offscreen à valider | **TSK58 (07-12-2026) : filtre agent dual — participations dans « Journeys », états de relation (StateAgent) dans « Relationships »/« Preview » (RG077)** |

### Visualisation

| FN | Titre | Statut | Point d'entrée UI (menu) | Use case / service | Modèle | Test appli (T-xxx) | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN028 | Naviguer dans l'espace de travail | partial | — | ui/views/journeys_workspace.py (grille 20/80, scène 4000×4000 extensible, auto-scroll 50 px) | — | — | test offscreen à valider |
| FN029 | Filtrer l'affichage par parcours | implemented | Affichage › Parcours (menu dynamique, FN026) | core/services/journey_filter_service.py (visible_relationship_state_ids, visible_state_transition_ids — RG075) ; ui/views/journeys_workspace.py + ui/views/relationships_workspace.py ; ui/main_window.py (Display › Parcours) | — | — | tests/test_journeys/test_journey_filter_service.py ; tests/test_relations/test_relationships_view_offscreen.py (test_journey_filter_dims_states_outside_the_filtered_journey) ; **TSK58 (07-12-2026) : le filtre couvre aussi les états/transitions d'état** ; rendu visuel offscreen à valider sur poste de dev |

### Agents et participations

| FN | Titre | Statut | Point d'entrée UI (menu) | Use case / service | Modèle | Test appli (T-xxx) | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN030 | Associer des agents à un bloc | implemented | Add Participation (menu contextuel du bloc, vue « Journeys ») ; Add Participation (Projet › Agents) — libellé normalisé TSK39 séance 12 1.3 ; liste « Agents » du dialogue d'édition du bloc (TSK39 3.1) | usecases/participation_management/ (associate/dissociate) ; core/services/participation_service.py ; ui/dialogs/agent_association_dialog.py ; ui/main_window.py (_open_association_dialog, _show_workspace_context_menu) | — | — | tests/test_agents/test_participation_usecases.py ; tests/test_tsk39/ |
| FN031 | Gérer les agents du projet | implemented | Project › Agents (New.../Edit.../Copy/Delete.../Add Participation) | usecases/agent_management/ (create/update/duplicate/delete) ; ui/dialogs/agent_dialog.py, agent_selection_dialog.py ; ui/main_window.py | — | — | tests/test_agents/test_agent_usecases.py |
| FN032 | Naviguer entre les vues (navigation croisée) | implemented | menu contextuel « View in Journeys » (vue « Relationships ») + focus depuis « Journeys » | ui/main_window.py (_view_state_anchor_in_journeys, _last_journeys_block_id) ; ui/views/relationships_workspace.py (focus_state) ; ui/views/journeys_workspace.py (focus_block) | — | tests/test_relations/test_relationships_view_offscreen.py ; tests/test_relations/test_main_window_smoke_offscreen.py | TSK57 (07-12-2026) : navigation croisée dans les deux sens entre « Journeys » et « Relationships » |
| FN033 | Aperçu de lecture (vue « Preview ») | implemented | View › Preview (onglet « Preview ») | core/services/preview_service.py ; ui/views/preview_workspace.py ; ui/main_window.py (onglet + panneau latéral + view_preview) ; ui/widgets/tab_bar.py ; config.json (link_color) | — | — | tests/test_preview/ (18 tests : service + offscreen) ; conception docs/conception/05_preview-FR.md (TSK37), implémentée TSK38 séance 11 ; **TSK53 séance 14 : état `typ (kind)` sur les lignes Relationships:**  ; **TSK58 (07-12-2026) : états ancrés au bloc rendus dans l'aperçu (RG075), filtre agent sur les états, pas sur les blocs (RG077)** |

### Relations entre agents

| FN | Titre | Statut | Point d'entrée UI (menu) | Use case / service | Modèle | Test appli (T-xxx) | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN034 | Gérer un état de relation (créer/éditer/supprimer : libellé, type, bloc d'ancrage, agents participants, note, contenu) | implemented | Projet › Relations (Nouvelle.../Éditer.../Supprimer...) ; menu contextuel de la vue « Relationships » | usecases/relationship_management/ (create/update/delete_relationship_state_usecase) ; ui/dialogs/state_dialog.py + state_selection_dialog.py ; ui/main_window.py (_new_state/_edit_state/_delete_state) | core/models/data_model.py (Relationship_state, StateAgent) | tests/test_relations/test_relationship_usecases.py ; tests/test_relations/test_relationships_view_offscreen.py | RG071 (typé + ancré, unicité (état, agent)), RG072 (ancrage), RG076 (cascade) ; remplace l'ancienne relation binaire — TSK55–TSK57 (07-12-2026) |
| FN040 | Gérer une transition entre états de relation (paire ordonnée source → cible, note) | implemented | Projet › Relations › Transitions (Nouvelle/Éditer.../Supprimer...) ; création port-à-port dans la vue « Relationships » | usecases/relationship_management/ (create/update/delete_state_transition_usecase) ; ui/dialogs/state_transition_dialog.py + state_transition_selection_dialog.py ; ui/main_window.py (_start_state_transition_creation, _on_state_transition_created) | core/models/data_model.py (State_transition) | tests/test_relations/test_state_transition_usecases.py | RG073 (paire ordonnée unique), RG074 (pas de cycle par parcours) — TSK56–TSK57 (07-12-2026) |

### Conditions

| FN | Titre | Statut | Point d'entrée UI (menu) | Use case / service | Modèle | Test appli (T-xxx) | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN035 | Gérer la condition d'un bloc Condition | **removed** (TSK39 séance 12, 3.2 : condition structurée retirée du modèle) | — | — | — | — | — |

### Vue « Relations »

| FN | Titre | Statut | Point d'entrée UI (menu) | Use case / service | Modèle | Test appli (T-xxx) | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN036 | Vue « Relationships » : graphe de cartes d'état (badge = libellé du bloc d'ancrage, bordure = couleur `state_type_colors` du type) reliées par les transitions d'état ; filtres parcours/agent (RG075/RG077) | implemented | onglet « Relationships » ; menus contextuels des cartes d'état ; Projet › Relations | ui/views/relationships_workspace.py ; ui/nodes/state_node.py ; ui/main_window.py (intégration, _show_relationships_context_menu, _view_state_anchor_in_journeys) | core/models/view_model.py (WorkspaceLayout.state_nodes / state_transition_connections) ; core/services/relationship_service.py | tests/test_relations/test_relationships_view_offscreen.py | remplace la matrice agent×agent (RG069/RG070 supprimées) — TSK57 (07-12-2026) ; rendu offscreen à valider sur poste de dev |

### Configuration

| FN | Titre | Statut | Point d'entrée UI (menu) | Use case / service | Modèle | Test appli (T-xxx) | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FN037 | Liste des types d'état de relation | implemented | — | core/services/relationship_service.py (state_types, validate_state_type) | config.json `state_types` + `state_type_colors` | tests/test_relations/test_relationship_service.py (test_fn037_*) | renommée « types d'état » (refonte TSK54) ; `relationship_types` supprimée de la configuration — TSK55 (07-12-2026) |

### Hors périmètre MVP / à définir en phase de conception

| FN | Titre | Statut | Point d'entrée UI (menu) | Use case / service | Modèle | Test appli (T-xxx) | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |

## C. Entrées du menu général (`05_menu-*.yaml`)

| Chemin | Libellé | Raccourci | Statut | Clé `main_window.py` |
| --- | --- | --- | --- | --- |
| Fichiers | Fichiers |  | not-started | — |
| Fichiers › Nouveau projet... | Nouveau projet... | Ctrl+N | partial | menu_actions['new'] |
| Fichiers › Ouvrir... | Ouvrir... | Ctrl+O | partial | menu_actions['open'] |
| Fichiers › Fermer | Fermer | Ctrl+W | partial | menu_actions['close'] |
| Fichiers › Enregistrer | Enregistrer | Ctrl+S | partial | menu_actions['save'] |
| Fichiers › Enregistrer sous... | Enregistrer sous... | Ctrl+Shift+S | partial | menu_actions['save_as'] |
| Fichiers › Exporter le projet... | Exporter le projet... |  | implemented | menu_actions['export_project'] (TSK42 séance 12) |
| Fichiers › Exporter la carte... | Exporter la carte... |  | greyed-MVP | — (reste grisée, TSK42) |
| Fichiers › Importer une carte... | Importer une carte... |  | greyed-MVP | — |
| Fichiers › Projets récents | Projets récents |  | greyed-MVP | — |
| Fichiers › Quitter | Quitter | Ctrl+Q | partial | menu_actions['quit'] |
| Édition | Édition |  | greyed-MVP | — |
| Édition › Annuler | Annuler | Ctrl+Z | greyed-MVP | — |
| Édition › Rétablir | Rétablir | Ctrl+Y | greyed-MVP | — |
| Édition › Couper | Couper | Ctrl+X | greyed-MVP | — |
| Édition › Copier | Copier | Ctrl+C | greyed-MVP | — |
| Édition › Coller | Coller | Ctrl+V | greyed-MVP | — |
| Affichage | Affichage |  | partial | — |
| Affichage › Parcours | Parcours |  | implemented | main_window._rebuild_journey_menu (dynamique, cochable, FN026/FN029 ; marque « (default) » le parcours par défaut, TSK39 5.1 séance 14) |
| Affichage › Agent | Agent |  | implemented | main_window._rebuild_agent_menu (dynamique, cochable, « Tous les agents » + un par agent, FN039/RG063) |
| Affichage › Zoom | Zoom |  | not-started | — |
| Affichage › Zoom › Avant | Avant | Ctrl+= | greyed-MVP | — |
| Affichage › Zoom › Arrière | Arrière | Ctrl+- | greyed-MVP | — |
| Affichage › Zoom › Réinitialiser | Réinitialiser | Ctrl+0 | greyed-MVP | — |
| Projet | Projet |  | partial | — |
| Projet › Vue | Vue |  | stub | menu_actions['view_*'] (stubs — vues activées par la barre d'onglets) |
| Projet › Vue › Agents | Agents |  | stub | menu_actions['view_agents'] (ordre inversé séance 09, TSK28 : Agents avant Parcours) |
| Projet › Vue › Parcours | Parcours |  | stub | menu_actions['view_journeys'] (vue active par défaut inchangée, TSK28) |
| Projet › Vue › Relations | Relations |  | stub | menu_actions['view_relationships'] |
| Projet › Vue › Export | Export |  | stub | menu_actions['view_export'] |
| Projet › Agents | Agents |  | implemented | menu_actions['agents_*'] (TSK18 ; AGENT_DEPENDENT pour edit/copy/delete/associate) |
| Projet › Agents › Nouveau... | Nouveau... |  | implemented | main_window._new_agent (dialogue + use case + carte ajoutée dans la vue « Agents », TSK19b) |
| Projet › Agents › Éditer... | Éditer... |  | implemented | main_window._edit_agent (agent optionnel = carte du menu contextuel, TSK19b) |
| Projet › Agents › Copier | Copier |  | implemented | main_window._copy_agent |
| Projet › Agents › Supprimer... | Supprimer... |  | implemented | main_window._delete_agent (confirmation RG033 comptée, carte retirée TSK19b) |
| Projet › Agents › Add Participation | Add Participation |  | implemented | main_window._associate_agent_with_block → _open_association_dialog (FN030) ; grisée hors vue « Journeys » + bloc sélectionné (TSK39 1.3) |
| Projet › Blocs | Blocs |  | implemented | menu_actions['blocks_*'] |
| Projet › Blocs › Nouveau | Nouveau |  | implemented | menu_actions['blocks_new'] |
| Projet › Blocs › Nouveau › Scène | Scène |  | implemented | menu_actions['blocks_new_scene'] |
| Projet › Blocs › Nouveau › Pivot | Pivot |  | implemented | menu_actions['blocks_new_pivot'] |
| Projet › Blocs › Nouveau › Condition | Condition |  | implemented | menu_actions['blocks_new_condition'] |
| Projet › Blocs › Nouveau › Fin | Fin |  | implemented | menu_actions['blocks_new_ending'] |
| Projet › Blocs › Éditer... | Éditer... |  | implemented | menu_actions['blocks_edit'] (BlockDialog, FN015) |
| Projet › Blocs › Copier | Copier |  | implemented | menu_actions['blocks_copy'] (FN016) |
| Projet › Blocs › Supprimer... | Supprimer... |  | implemented | menu_actions['blocks_delete'] (FN018) |
| Projet › Transitions | Transitions |  | implemented | menu_actions['transitions_*'] |
| Projet › Transitions › Nouvelle | Nouvelle |  | implemented | menu_actions['transitions_new'] (FN020, tracé) |
| Projet › Transitions › Éditer... | Éditer... |  | implemented | menu_actions['transitions_edit'] (TransitionDialog, FN021) |
| Projet › Transitions › Supprimer... | Supprimer... |  | implemented | menu_actions['transitions_delete'] (FN022) |
| Projet › Parcours | Parcours |  | implemented | menu_actions['journeys_*'] |
| Projet › Parcours › Nouveau | Nouveau |  | implemented | menu_actions['journeys_new'] (FN023) |
| Projet › Parcours › Éditer... | Éditer... |  | implemented | menu_actions['journeys_edit'] (JourneySelectionDialog puis JourneyDialog, FN024 — TSK39 5.2 séance 14) |
| Projet › Parcours › Copier | Copier |  | **removed** (TSK39 séance 12, 1.9) | — |
| Projet › Parcours › Définir par défaut... | Définir par défaut... |  | implemented | menu_actions['journeys_set_default'] (FN038) |
| Projet › Parcours › Supprimer... | Supprimer... |  | implemented | menu_actions['journeys_delete'] (FN027) |
| Projet › Relations | Relations |  | implemented | menu_actions['relationships_*'] (TSK57 : états de relation, FN034) |
| Projet › Relations › Nouvelle... | Nouvelle... |  | implemented | menu_actions['relationships_new'] (FN034 — crée un état de relation, TSK57) |
| Projet › Relations › Éditer... | Éditer... |  | implemented | menu_actions['relationships_edit'] (FN034, ≥ 1 état — StateSelectionDialog, TSK57) |
| Projet › Relations › Supprimer... | Supprimer... |  | implemented | menu_actions['relationships_delete'] (FN034, confirmation, TSK57) |
| Projet › Relations › Transitions | Transitions |  | implemented | sous-menu menu_actions['state_transitions_*'] (FN040, TSK57) |
| Projet › Relations › Transitions › Nouvelle | Nouvelle |  | implemented | menu_actions['state_transitions_new'] (FN040, TSK57) |
| Projet › Relations › Transitions › Éditer... | Éditer... |  | implemented | menu_actions['state_transitions_edit'] (FN040, TSK57) |
| Projet › Relations › Transitions › Supprimer... | Supprimer... |  | implemented | menu_actions['state_transitions_delete'] (FN040, TSK57) |
| À propos | À propos |  | not-started | — |
| À propos › Historique des changements | Historique des changements |  | partial | menu_actions['change_log'] |
| À propos › À propos d'Hyperscript | À propos d'Hyperscript |  | partial | menu_actions['about'] |

## D. Scénarios d'utilisation (`01_user_stories-*.md`)

| SU | Titre | FN couvertes | Statut agrégé |
| --- | --- | --- | --- |
| SU001 | Gérer un projet narratif | FN001, FN002, FN005, FN006, FN007, FN008, FN009, FN010, FN011 | not-started |
| SU002 | Gérer une carte narrative | FN012, FN013 | not-started |
| SU003 | Gérer un bloc narratif | FN014, FN015, FN016, FN017, FN018, FN019 | partial |
| SU004 | Gérer une transition entre blocs | FN020, FN021, FN022 | implemented |
| SU005 | Gérer un parcours | FN019, FN023, FN024, FN026, FN027, FN038 | implemented |
| SU006 | Visualiser la carte narrative (vue « Parcours ») | FN017, FN028, FN029 | partial |
| SU007 | Exporter la carte narrative | FN013, FN033 | implemented | export HTML via « Files › Export Project... » (TSK42 séance 12 ; écrit directement dans le dossier choisi, TSK39 5.3 séance 14) ; échange JSON entre projets post-MVP |
| SU008 | Gérer les participations agent-bloc | FN030, FN031 | implemented |
| SU009 | Gérer la vue agents — re-conçue séance 04 (points d'ancrage + cartes agent, TSK19b) | FN031, FN032 | implemented |
| SU010 | Visualiser l'aperçu de lecture (vue « Preview ») | FN033 | implemented |
| SU011 | Gérer une relation entre agents (chaîne d'états de relation) | FN034, FN037 | implemented — refonte TSK54 réalisée (TSK55–TSK57, 07-12-2026) |
| SU012 | Gérer la vue « Relationships » — graphe de cartes d'état (refonte TSK54) | FN032, FN036 | implemented — TSK57 (07-12-2026) |
| SU013 | Gérer une transition entre états de relation | FN040 | implemented — TSK56–TSK57 (07-12-2026) |
