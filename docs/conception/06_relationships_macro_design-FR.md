# Conception — Macro-conception du mécanisme de gestion des relations (vue « Relationships » et relations agent-agent)

Document initialisé pour la tâche **TSK54** (macro-conception du nouveau mécanisme de gestion des relations, mode analyse — livrables documentaires uniquement).

## Objectif

Retrouver **toutes les références à « Relationships »** dans `docs/conception/` et `docs/specification/` (hors ce document) afin de constituer la base documentaire de la re-conception (TSK53 a montré en test que le mécanisme actuel, états `kind` compris, devait être repensé de bout en bout).

## Méthode

Revue exhaustive des deux dossiers (recherche de « Relationships » ligne à ligne) : **86 lignes référencées dans 16 fichiers**, listées ci-dessous (`fichier:ligne — extrait`).

## Points chauds identifiés

- **Règles métier** : RG035 (unicité bloc/paire + `kind`), RG069 (matrice, état dérivé), RG070 (triangle, ordre des axes), RG048 (filtre), RG055 (menu contextuel), RG060 (layouts) — `02_business_rules-*`.
- **Features** : FN034 (CRUD relation), FN036 (vue « Relationships »), FN029 (filtre), FN032 (navigation croisée), FN033 (Preview) — `03_features-*`.
- **User stories** : SU011 (relations), SU012 (vue « Relationships ») — `01_user_stories-*`.
- **Interface** : `04_interface-*` §6 (maquette de la vue), onglets, panneau latéral partagé.
- **Menu** : `05_menu-*.yaml` — entrées `Project › Relationships`, `Display`, menus contextuels, vues nommées.
- **Conception** : `03_conception-*` (§3 espace de travail), `04_relationships_matrix-*` (document dédié à la matrice), `05_preview-*` (rendu des relations).

## Revue exhaustive des références


### `docs/conception/03_conception-EN.md`
- `docs/conception/03_conception-EN.md:71` — 3. **"Relationships" workspace** (anticipated by planoscript `99_mvp_scope-FR.md` §5): graph of agents, arcs labeled by type, annotated w…
- `docs/conception/03_conception-EN.md:98` — 6. Mockup of the « Relationships » view to be defined during the design phase.
- `docs/conception/03_conception-EN.md:108` — 14. Same-session clarifications (features): deleting a journey → **reassignment of its blocks' attachments to the default journey** (no o…
- `docs/conception/03_conception-EN.md:111` — `05_menu-FR.yaml`) — **Files** in planoscript order with separators (New Project..., Open..., Close, Save, Save as..., sep., Export Map..…

### `docs/conception/03_conception-FR.md`
- `docs/conception/03_conception-FR.md:69` — 3. **Espace de travail « Relations »** (EN : « Relationships ») (anticipé par `99_mvp_scope-FR.md` §5 de planoscript) : graphe des agents…
- `docs/conception/03_conception-FR.md:109` — `05_menu-FR.yaml`) — **Files** dans l'ordre planoscript avec séparateurs (New Project..., Open..., Close, Save, Save as..., sép., Export …

### `docs/conception/04_relationships_matrix-EN.md`
- `docs/conception/04_relationships_matrix-EN.md:1` — # Design — "Relationships" matrix (agent × agent), closer to the planoscript model
- `docs/conception/04_relationships_matrix-EN.md:4` — - **Context**: the "Relationships" view (TSK27) used a read-only `QTableWidget` with natively movable headers and a single shared row/col…
- `docs/conception/04_relationships_matrix-EN.md:17` — 4. **Clickable cell** (no checkbox): left click on cell (A, B) → **creation** dialog (pair A-B + current block pre-filled) when no relati…

### `docs/conception/04_relationships_matrix-FR.md`
- `docs/conception/04_relationships_matrix-FR.md:1` — # Conception — Matrice « Relationships » (agent × agent), rapprochement du modèle planoscript
- `docs/conception/04_relationships_matrix-FR.md:4` — - **Contexte** : la vue « Relationships » (TSK27) utilisait un `QTableWidget` read-only avec en-têtes movable natifs et un ordre partagé …
- `docs/conception/04_relationships_matrix-FR.md:17` — 4. **Cellule cliquable** (pas de coche) : clic gauche sur la cellule (A, B) → dialogue de **création** (paire A-B + bloc courant pré-remp…

### `docs/conception/05_preview-EN.md`
- `docs/conception/05_preview-EN.md:19` — e) Journey: sequence of narrative blocks from Start to End for the current journey, in reading-sequence order (RG044) — each block with `…

### `docs/conception/05_preview-FR.md`
- `docs/conception/05_preview-FR.md:19` — e) Parcours : séquence des blocs narratifs depuis Start jusqu'à End pour le parcours courant, dans l'ordre de la séquence de lecture (RG0…

### `docs/specification/01_user_stories-EN.md`
- `docs/specification/01_user_stories-EN.md:136` — - Per block, the export renders: label as a paragraph title and content as body text (label only if the content is empty); transitions ar…
- `docs/specification/01_user_stories-EN.md:213` — ## SU012: Manage the "Relationships" view
- `docs/specification/01_user_stories-EN.md:216` — - The "Relationships" view displays **all the project's agents**, even those with no (yet) relationship.
- `docs/specification/01_user_stories-EN.md:221` — - Cross-navigation: from "Relationships", "View in Journeys view" switches to "Journeys" and focuses the relationship's anchor block (FN0…
- `docs/specification/01_user_stories-EN.md:222` — - **MVP scope**: the "Relationships" view (matrix + side panel) is part of the MVP.

### `docs/specification/01_user_stories-FR.md`
- `docs/specification/01_user_stories-FR.md:137` — - Restitution par bloc : libellé en titre de paragraphe et contenu en corps de texte (libellé seul si le contenu est vide) ; les transiti…
- `docs/specification/01_user_stories-FR.md:214` — ## SU012 : Gérer la vue « Relationships »
- `docs/specification/01_user_stories-FR.md:217` — - La vue « Relationships » affiche **tous les agents du projet**, même ceux qui n'ont (pas encore) aucune relation.
- `docs/specification/01_user_stories-FR.md:222` — - Navigation croisée : depuis « Relationships », « Voir dans la vue Journeys » bascule vers « Journeys » et met le focus sur le bloc d'an…
- `docs/specification/01_user_stories-FR.md:223` — - **Périmètre MVP** : la vue « Relationships » (matrice + panneau latéral) fait partie du MVP.

### `docs/specification/02_business_rules-EN.md`
- `docs/specification/02_business_rules-EN.md:214` — - **Description** : The journey filter displays either all journeys or a single one, in the views bearing on the narrative map ("Journeys…
- `docs/specification/02_business_rules-EN.md:246` — - **Description** : The cross-view navigation focus (including the "Relationships" view) is a temporary visual state: it marks neither th…
- `docs/specification/02_business_rules-EN.md:264` — - **Description** : Graphical representation metadata (block positions, row/column order of the "Relationships" matrix — RG070) are store…
- `docs/specification/02_business_rules-EN.md:300` — - **Description** : In the "Relationships" view, the matrix displays **all the project's agents**, even those with no relationship; cell …
- `docs/specification/02_business_rules-EN.md:304` — - **Description** : In the "Relationships" view, the matrix is an **upper triangle** (revised session 10, TSK32): rows and columns carry …

### `docs/specification/02_business_rules-FR.md`
- `docs/specification/02_business_rules-FR.md:214` — - **Description** : Le filtre de parcours affiche soit tous les parcours, soit un seul, dans les vues portant sur la carte narrative (vue…
- `docs/specification/02_business_rules-FR.md:264` — - **Description** : Les métadonnées de représentation graphique (positions des blocs, ordre des lignes/colonnes de la matrice « Relations…
- `docs/specification/02_business_rules-FR.md:300` — - **Description** : Dans la vue « Relationships », la matrice affiche **tous les agents du projet**, même ceux qui n'ont aucune relation …
- `docs/specification/02_business_rules-FR.md:304` — - **Description** : Dans la vue « Relationships », la matrice est en **triangle supérieur** (révision séance 10, TSK32) : les lignes et l…

### `docs/specification/03_features-EN.md`
- `docs/specification/03_features-EN.md:139` — - Each block is rendered by its label (paragraph title) and its content (body text); if the content is empty, only the label is displayed…
- `docs/specification/03_features-EN.md:323` — - **Description**: Display either all blocks and transitions of the map, or only those of the active journey — in the views bearing on th…
- `docs/specification/03_features-EN.md:329` — - **The filter applies to the views bearing on the narrative map** ("Journeys" view, "Relationships" view, "Preview" preview — **not to t…
- `docs/specification/03_features-EN.md:364` — - From the "Relationships" view, "View in Journeys view" switches to the "Journeys" view and sets the focus on a relationship's anchor bl…
- `docs/specification/03_features-EN.md:365` — - From the "Journeys" view, switching to the "Relationships" view selects in the side panel the block currently selected in "Journeys" if…
- `docs/specification/03_features-EN.md:373` — - The "Preview" tab is present in the tab bar next to the "Agents", "Journeys" and "Relationships" views; menu entry "View > Preview" act…
- `docs/specification/03_features-EN.md:378` — - Rendered sections: a) project (`lb`); b) agent list `lb (typ)` (links to g); c) map (`lb`); d) journey list (links to e); e) journey: s…
- `docs/specification/03_features-EN.md:385` — # Relationships between agents
- `docs/specification/03_features-EN.md:389` — - **References**: SU011 ; menu "Project › Relationships".
- `docs/specification/03_features-EN.md:397` — - In the creation/edit dialog, the anchor block list is ordered by minimum rank across all journeys (ties by identifier) — same rule as t…
- `docs/specification/03_features-EN.md:415` — # "Relationships" view
- `docs/specification/03_features-EN.md:417` — ## FN036: "Relationships" view
- `docs/specification/03_features-EN.md:418` — - **Description**: Visualize in the "Relationships" workspace the agent × agent matrix of relationships between agents — each cell shows …
- `docs/specification/03_features-EN.md:428` — - The "Relationships" view is part of the MVP scope.
- `docs/specification/03_features-EN.md:454` — - Relationships involving more than two agents — post-MVP.
- `docs/specification/03_features-EN.md:455` — - Finalization of the scenarios and features of the "Agents" and "Relationships" views and of the "Preview" preview — after the design ph…

### `docs/specification/03_features-FR.md`
- `docs/specification/03_features-FR.md:140` — - Chaque bloc est rendu par son libellé (titre de paragraphe) et son contenu (corps du texte) ; si le contenu est vide, seul le libellé e…
- `docs/specification/03_features-FR.md:324` — - **Description** : Afficher soit tous les blocs et transitions de la carte, soit seulement ceux du parcours actif — dans les vues portan…
- `docs/specification/03_features-FR.md:330` — - **Le filtre s'applique aux vues portant sur la carte narrative** (vue « Journeys », vue « Relationships », aperçu « Preview » — **pas à…
- `docs/specification/03_features-FR.md:366` — - Depuis la vue « Journeys », basculer sur la vue « Relationships » sélectionne dans le panneau latéral le bloc actuellement sélectionné …
- `docs/specification/03_features-FR.md:374` — - L'onglet « Preview » est présent dans la barre d'onglets à côté des vues « Agents », « Journeys », « Relationships » ; entrée « View › …
- `docs/specification/03_features-FR.md:379` — - Sections restituées : a) projet (`lb`) ; b) liste des agents `lb (typ)` (liens vers g) ; c) carte (`lb`) ; d) liste des parcours (liens…
- `docs/specification/03_features-FR.md:390` — - **Références** : SU011 ; menu « Project › Relationships ».
- `docs/specification/03_features-FR.md:398` — - Dans le dialogue de création/édition, la liste des blocs d'ancrage est ordonnée par rang minimal sur tous les parcours (ex æquo par ide…
- `docs/specification/03_features-FR.md:418` — ## FN036 : Vue « Relationships »
- `docs/specification/03_features-FR.md:419` — - **Description** : Visualiser dans l'espace de travail « Relationships » la matrice agent × agent des relations entre agents — chaque ce…
- `docs/specification/03_features-FR.md:429` — - La vue « Relationships » fait partie du périmètre MVP.

### `docs/specification/04_interface-EN.md`
- `docs/specification/04_interface-EN.md:33` — - "Relationships" view (adopted session 06, revised session 09 TSK29): right side panel width `relationships_view_panel_width_px`; **squa…
- `docs/specification/04_interface-EN.md:54` — - **Relationships** — agent-relationship matrix view (see section 6);
- `docs/specification/04_interface-EN.md:57` — - **MVP scope**: at minimum the "Journeys" and "Preview" tabs; "Agents" and "Relationships" according to the view scope to be decided. *T…
- `docs/specification/04_interface-EN.md:62` — - **Right side panel** (TSK33, session 10): same shared widget as the "Relationships" view (`FiltersSidePanel`, width `side_panel_width_p…
- `docs/specification/04_interface-EN.md:81` — ### 6. "Relationships" view — mockup adopted session 06 (SU012 / FN036)
- `docs/specification/04_interface-EN.md:86` — - **Current block selection**: by default the **Start** block (which belongs to all journeys — business rule adopted session 06, to be im…
- `docs/specification/04_interface-EN.md:88` — - **Selection and menus**: single selection (RG049); **right click** on an active cell or an agent header card opens the context menu ali…
- `docs/specification/04_interface-EN.md:89` — - **MVP scope**: the "Relationships" view (matrix + side panel) is part of the MVP.
- `docs/specification/04_interface-EN.md:96` — - Rendered sections (internal anchors b→g, d→e): a) project (`lb`); b) agent list `lb (typ)` (links to g); c) map (`lb`); d) journey list…
- `docs/specification/04_interface-EN.md:120` — 3. Mockup of the "Relationships" view — **adopted session 06** (see section 6).

### `docs/specification/04_interface-FR.md`
- `docs/specification/04_interface-FR.md:33` — - Vue « Relationships » (actée séance 06, révisée séance 09 TSK29) : largeur du panneau latéral droit `relationships_view_panel_width_px`…
- `docs/specification/04_interface-FR.md:54` — - **Relationships** — vue matrice des relations agent-agent (voir section 6) ;
- `docs/specification/04_interface-FR.md:57` — - **Périmètre MVP** : au minimum les onglets « Journeys » et « Preview » ; « Agents » et « Relationships » selon le périmètre des vues à …
- `docs/specification/04_interface-FR.md:62` — - **Panneau latéral droit** (TSK33, séance 10) : même widget partagé que la vue « Relationships » (`FiltersSidePanel`, largeur `side_pane…
- `docs/specification/04_interface-FR.md:81` — ### 6. Vue « Relationships » — maquette actée séance 06 (SU012 / FN036)
- `docs/specification/04_interface-FR.md:86` — - **Sélection du bloc courant** : par défaut le bloc **Start** (qui appartient à tous les parcours — règle métier actée séance 06, à impl…
- `docs/specification/04_interface-FR.md:88` — - **Sélection et menus** : sélection unique (RG049) ; le **clic droit** sur une case active ou une carte d'agent ouvre le menu contextuel…
- `docs/specification/04_interface-FR.md:89` — - **Périmètre MVP** : la vue « Relationships » (matrice + panneau latéral) fait partie du MVP.
- `docs/specification/04_interface-FR.md:96` — - Sections restituées (ancres internes b→g, d→e) : a) projet (`lb`) ; b) liste des agents `lb (typ)` (liens vers g) ; c) carte (`lb`) ; d…
- `docs/specification/04_interface-FR.md:120` — 3. Maquette de la vue « Relationships » — **actée séance 06** (voir section 6).

### `docs/specification/05_menu-EN.yaml`
- `docs/specification/05_menu-EN.yaml:73` — note: "The filter applies to the views bearing on the narrative map (Journeys, Relationships, Preview), not to the Agents view; not persi…
- `docs/specification/05_menu-EN.yaml:99` — - name: Relationships
- `docs/specification/05_menu-EN.yaml:153` — - name: Relationships
- `docs/specification/05_menu-EN.yaml:170` — description: "The context menu must remain dynamically aligned with the application menu (same actions and handlers), according to the ac…
- `docs/specification/05_menu-EN.yaml:176` — Workspaces (views) are referenced by name, without numbering: Journeys, Agents, Relationships, Preview.

### `docs/specification/05_menu-FR.yaml`
- `docs/specification/05_menu-FR.yaml:170` — description: "Le menu contextuel doit rester aligné dynamiquement sur le menu applicatif (mêmes actions et gestionnaires), selon la vue a…

---

## Premier retour TSC sur la vision macro (séance 14, 04-12-2026)

**Vision proposée** : traiter les relations comme les blocs — enchaînement linéaire d'**états de relation** (initial → … → final) reliés par des transitions, chaque état ancré à un ou plusieurs blocs narratifs ; représentation graphique identique à celle des parcours (cartes d'états + badges d'ancrage + transitions) ; plus de matrice « Relationships » ni de « Block Sequence » sous le filtre agent. Les états initiaux/finaux signalent l'ancrage aux blocs de début/fin des parcours, pas le début/la fin sémantique de la relation. Un état peut appartenir à plusieurs parcours, avec embranchements (états « pivot » / « condition »), donc des évolutions différentes selon les parcours. Les relations peuvent dépasser deux agents.

### Cohérence globale — les atouts

1. **Alignement fort avec le modèle existant** : blocs = nœuds + transitions (RG028, matrice des types), parcours = séquences (RG044, `journey_node.sequence_order`), participations = badges sur les blocs. Faire des états de relation des « nœuds d'un second graphe » réutilise exactement ces mécanismes : `BaseGraphicsWorkspace` (TSK47, `src/ui/views/base_workspace.py:38`), `BaseNode`/`Connection`, les use cases de gestion de parcours et de transitions, la persistance des layouts (RG060), les filtres (FN029/RG048).
2. **La sémantique d'ancrage initial/final aux blocs de début/fin de parcours colle avec RG068** (le bloc Start appartient à tous les parcours) et évite d'inventer une horloge : le rang reste `sequence_order`.
3. **Multi-agents naturel** : les « participations » deviennent des « agents d'un état de relation » — le concept existe déjà (`Participation` agent↔bloc), à transposer agent↔état.
4. **Simplification UI réelle** : suppression de la matrice (RG069/RG070) et du Block Sequence ; une seule mécanique graphique (celle de « Journeys ») au lieu de deux.

### Difficultés à anticiper

1. **Deux graphes, un ancrage croisé** : état de relation ancré à un bloc narratif (badge d'ancrage) et bloc pouvant ancrer plusieurs états — navigation croisée à redéfinir (équivalent FN032), risque de confusion entre « Start » bloc et état initial.
2. **Modèle de données à refondre** : nouvelle entité (état de relation) + transitions d'états + attache aux parcours (généraliser `journey_node` ou créer `relationship_state_node`) + badges d'agents sur les états. Vocabulaire à concilier : `initial/evolution/final` (TSK53) vs `pivot/condition` (vision) vs types de blocs (Start/Scene/Pivot/Condition/End).
3. **Matrice d'enchaînement des états** (équivalent RG028) à définir ; cycles autorisés comme pour les parcours ?
4. **Migration des projets existants** : relations (bloc, paire, typ, kind) → états (une relation = un état ancré à son bloc, kind → type d'état).
5. **Preview / export** : le rendu actuel des relations par bloc d'ancrage est à refondre (séquence d'états du parcours, historique = la séquence elle-même).
6. **Filtres** : la nouvelle vue « états de relation » doit participer au filtre de parcours (FN029) ; le filtre agent (FN039) change de sens (plus de Block Sequence).
7. **Unicité à redéfinir** : RG035 (bloc, paire) disparaît — nouvelle règle, ex. un seul état ancré par bloc, ou badges multiples autorisés ?
8. **Chantier lourd** : modèle + JSON + migration + use cases + nouvelle vue (tab +1, menus, contextuels, snap) + specs + tests — à découper en tâches ; TSK52 (éclater `main_window.py`) serait un prérequis utile.

### Questions ouvertes pour la suite

- (a) Un état de relation = un type parmi {initial, pivot, condition, evolution, final}, ou réutilisation des types de blocs ?
- (b) L'ancrage d'un état à un bloc narratif est-il unique (un badge par bloc) ou multiple ?
- (c) La vue « états de relation » est-elle un onglet séparé ou une surcouche de « Journeys » ?
- (d) Que deviennent SU012/FN036 (vue matrice) — remplacées par une FN dédiée ?

---

## Décisions TSC (séance 14, 04-12-2026) — vision macro

- **Règles propres** : les règles du mécanisme de gestion des relations seront sensiblement différentes de celles des blocs narratifs (RG068 **non** commune aux deux).
- **Sémantique** : choisie pour éviter les confusions autant que faire se peut.
- **Première tâche de re-conception** : la refonte du **modèle de données**.
- **Enchaînement des états** : strictement **linéaire, sans cycles** (sauf si la conception détaillée y revient ultérieurement).
- **Migration des projets existants** : **ignorée**.
- **Preview** : la vue d'aperçu pourra être **désactivée** jusqu'à ce que le nouveau mécanisme soit pleinement opérationnel.
- **Types d'état** : spécifiques aux entités **State** (présentes dans une version de planoscript, supprimées alors car le modèle ne répondait pas au besoin).
- **Ancrage aux blocs** : chaque état **initial** ancré à un et un seul bloc, le bloc **Start** ; chaque état **final** ancré au bloc **End** du parcours auquel il est rattaché ; pour les autres états, à trancher ultérieurement.
- **Vue** : visualisation et gestion toujours dans la vue **Relationships**, complètement revue (même apparence que la vue Journeys).
- **Specs** : SU012 et FN036 à **réécrire**.

### Réponses aux questions ouvertes (séance 14)

- **Changement de sens du filtre agent (FN039)** : aujourd'hui, sous filtre agent, restent pleinement visibles les blocs auxquels l'agent participe, les transitions entre blocs visibles, et les **participations/relations dont le bloc d'ancrage est visible** (FN039/RG063) ; dans la vue « Relationships », les agents non concernés sont estompés, la création de relation les concernant interdite (RG069) et le panneau liste les blocs (Block Sequence). **Avec le nouveau mécanisme** (plus de matrice ni de Block Sequence sous le filtre agent) : le filtre agent porte directement sur les **états de relation auxquels l'agent est rattaché** (badge d'agent sur l'état) dans la vue Relationships revue — ne restent visibles que ces états, leurs transitions et leurs blocs d'ancrage. Dans « Journeys »/Preview, il continue de porter sur les blocs via les participations directes ; à trancher : un bloc reste-t-il visible aussi via un état de relation ancré auquel l'agent participe ?
- **Rappel RG035 (unicité)** : une relation est binaire (deux agents **distincts**, paire non ordonnée stockée triée), typée (liste de config), ancrée à exactement un bloc, et il ne peut exister **qu'une seule relation par couple (bloc, paire d'agents)**. **Avec le nouveau mécanisme, RG035 disparaît**, remplacée par les règles des états (initial ancré au Start, final au End du parcours, enchaînement linéaire sans cycle).

---

## Proposition de modèle de données v1 (séance 14, TSK54) — remplacement de `Relationship`

**Principe** : une relation = une **chaîne linéaire d'états** (sans cycle), chaque état ancré à un bloc narratif et rattaché à un ou plusieurs parcours — à la façon des blocs, mais avec ses propres règles (RG068 non commune).

### Schéma (cardinalités)

```
Project 1───* NarrativeMap 1───* Block            (inchangé)
                     │
                     ├── 1───* Journey 1───* Journey_node (block_id)   (inchangé)
                     │
                     ├── 1───* RelationshipState      (nouveau — remplace Relationship)
                     │        │ *───0..1 Block      (anchor_block_id : initial→Start, final→End du parcours, autres à trancher)
                     │        │ *───* Agent via StateAgent (state_id, agent_id)
                     │        │ *───* Journey via StateJourney (state_id, journey_id, sequence_order)
                     │        │ 1───0..1 StateTransition sortante (chaîne linéaire : ≤1 entrante, ≤1 sortante)
                     │        │ (option) *───1 Relationship coquille (relationship_id) si agrégat conservé
                     │
                     └── 1───* StateTransition (from_state_id → to_state_id, note, dates)
```

### Entités proposées

| Entité | Champs | Remplace / notes |
|---|---|---|
| `RelationshipState` | id, lb, typ (type d'état spécifique State, liste de config `state_types`), anchor_block_id, note, content, dates | remplace `Relationship` ; typ ∈ types State (initial/pivot/condition/evolution/final — vocabulaire à figer) |
| `StateAgent` | id, state_id, agent_id, note?, dates | participation transposée agent↔état (multi-agents) ; unicité (state_id, agent_id) à valider |
| `StateJourney` | id, state_id, journey_id, sequence_order, dates | analogue de `Journey_node` pour les états (ou généralisation de `Journey_node` avec entity_type/entity_id) |
| `StateTransition` | id, from_state_id, to_state_id, note, dates | chaîne strictement linéaire sans cycles : chaque état a ≤1 transition entrante et ≤1 sortante |
| `Relationship` (option coquille) | id, lb, dates + `relationship_id` sur chaque état | agrégat « relation » = la chaîne ; à valider (stocké ou dérivé) |

### Cardinalités clés

- NarrativeMap 1 — * RelationshipState ; Block 1 — 0..* RelationshipState (ancrage ; initial→Start unique, final→End du parcours rattaché) ;
- RelationshipState * — * Agent (via StateAgent) ; RelationshipState * — * Journey (via StateJourney, avec rang `sequence_order`) ;
- StateTransition : from 1 — 1 to (chaîne linéaire, ≤1 de chaque côté) ;
- `Relationship` (l'ancien modèle : paire binaire + typ + bloc + kind) **supprimé** ; migration ignorée (décision TSC).

### Points à trancher ensuite

- (a) Agrégat `Relationship` coquille conservé (avec `relationship_id`) ou relation = chaîne dérivée ?
- (b) Ancrage des états non initial/final : un seul bloc ou plusieurs ?
- (c) `StateJourney` dédié ou `Journey_node` généralisé (entity_type) ?
- (d) Vocabulaire des types d'état (`state_types` en config) : {initial, evolution, pivot, condition, final} ?
- (e) Unicité (state, agent) dans `StateAgent` ; un état peut-il lier 0 agent ?
- (f) L'enchaînement linéaire interdit les embranchements : les états pivot/condition restent des maillons de la chaîne (l'évolution différente par parcours vient des chaînes distinctes par parcours, pas d'embranchements) — à confirmer.

---

## Réponses TSC et ajustements du modèle v1 (séance 14)

### 1. `Relationship` coquille supprimée (acté)

L'entité `Relationship` n'existe plus : **une relation = la chaîne d'états, dérivée** (pas d'agrégat stocké). Le modèle v1 est amendé en conséquence : pas de `relationship_id`, pas d'entité `Relationship`.

### 2. Attache des états aux parcours (acté en v1.1, **remis en cause en v1.2** — voir section dédiée ci-dessous)

Pourquoi j'avais proposé `StateJourney` : simple analogie. Mais **réutiliser `Journey_node` en le généralisant** est meilleur : un seul mécanisme d'attache + rang + filtre (RG041 appartenance dérivée, RG044 séquence, FN029 filtre de parcours). Proposition : généraliser `Journey_node` avec `entity_type` (`block` | `state`) + `entity_id` (en remplacement de `block_id`), ou garder `block_id` nullable + `state_id` nullable.

**Remis en cause en v1.2** : comme tout état de relation est **obligatoirement ancré** (`anchor_block_id` requis), l'appartenance d'un état à un parcours se **dérive de son bloc d'ancrage** — `Journey_node` reste **non généralisé** (décision v1.2, section ci-dessous).

### 3. Ancrage selon le type d'état → règles de gestion (acté)

L'ancrage (initial→Start, final→End du parcours) n'est **pas une contrainte du modèle** mais une **règle de gestion** à implémenter dans les use cases (comme RG068 pour les blocs, mais non commune).

### 4. Comparatif vocabulaire : types d'état (proposés) vs types de blocs (existants, Journeys)

| | Blocs narratifs (existant) | États de relation (proposé) |
|---|---|---|
| Types | `Start`, `Scene`, `Pivot`, `Condition`, `End` (config) | `initial`, `evolution`, `pivot`, `condition`, `final` (config `state_types`) |
| Rôle du premier/dernier | Start = début de la carte, rattaché à **tous** les parcours (RG068) ; End = fin | initial/final = **ancrage** aux blocs Start/End des parcours, pas début/fin sémantique de la relation |
| Enchaînement | matrice RG028 (branchements possibles : Pivot/Condition ont 0..n sorties) | strictement linéaire **par parcours** : séquence d'états d'un parcours sans cycle (voir §6) |
| Unicité | un Start par carte (RG068) ; unicité (bloc, agent) pour les participations | un initial ancré au Start ; un final ancré au End du parcours rattaché (règles de gestion) |
| Séquence | `sequence_order` par parcours (RG044) | dérivé du rang du bloc d'ancrage dans le parcours |

Correspondance : `initial`↔`Start`, `final`↔`End`, `pivot`/`condition` communs, `evolution`↔`Scene` (maillon neutre de la chaîne).

### 5. Unicité (state, agent) — explication

Dans `StateAgent` (state_id, agent_id), la question était : un même agent peut-il apparaître **deux fois** sur le même état ? Par analogie avec l'existant — « une participation unique par (bloc, agent) » (conception 03 §unicité) — la règle serait **une entrée `StateAgent` unique par (state_id, agent_id)**, sinon l'état afficherait deux badges identiques pour le même agent. C'est une règle de gestion à valider, pas un champ du modèle.

### 6. Linéarité des séquences d'états — explication et point à clarifier

La décision « strictement linéaire, sans cycles » peut se lire deux façons :
- **(A) Graphe global en chaîne** : chaque état a ≤1 transition entrante et ≤1 sortante, globalement. Alors un état partagé par deux parcours ne peut pas diverger : les deux parcours voient la **même** évolution. Cela contredit « évolutions différentes selon les parcours » dès que l'initial (ancré au Start commun) est partagé.
- **(B) Linéaire par parcours** (comme les blocs, RG028/RG041/RG044) : le graphe des états peut comporter des embranchements aux états pivot/condition, mais la **séquence d'états d'un parcours donné est linéaire et sans cycle** ; la divergence entre parcours vient des embranchements (un état pivot a plusieurs sorties, chaque parcours en suit une). C'est cohérent avec « évolutions différentes selon les parcours » et avec la réutilisation du mécanisme Journey_node.

**Recommandation** : retenir **(B)**, cohérent avec la vision initiale et le mécanisme des blocs. À confirmer par TSC.

---

## Ajustements v1.1 du modèle (séance 14, décisions TSC)

- **Vocabulaire `state_types` acté** : {`initial`, `evolution`, `pivot`, `condition`, `final`} (correspondance blocs : initial↔Start, final↔End, evolution↔Scene, pivot/condition communs).
- **`StateAgent` supprimé** : l'unicité du tuple (state_id, agent_id) allait de soi (clé de l'entité de relation), et surtout **les badges des états portent sur les blocs d'ancrage, pas sur les agents** — visuellement, la carte d'état affiche des badges de **blocs narratifs** (comme les badges de participation des blocs de la vue Journeys, transposés). Conséquence : les agents concernés par une relation se lisent via les blocs d'ancrage et leurs participations ; le modèle v1 n'a plus d'entité agent↔état — **remis en cause en v1.3** (`StateAgent` rétabli, voir section ci-dessous).
- **Linéarité : lecture (B) actée** — linéaire **par parcours** : le graphe des états peut brancher sur les états pivot/condition, la séquence d'états d'un parcours est linéaire et sans cycle (cohérent avec RG028/RG041/RG044).

### Modèle v1.1 (résumé)

- `RelationshipState` { id, lb, typ ∈ `state_types`, anchor_block_id, note, content, dates } — remplace `Relationship` (supprimée, migration ignorée) ;
- `StateTransition` { id, from_state_id, to_state_id, note, dates } — embranchements possibles aux pivot/condition, séquence linéaire sans cycle par parcours ;
- `Journey_node` **inchangé** (v1.2) : pas d'attache directe des états aux parcours — appartenance et rang d'un état dans un parcours **dérivés du bloc d'ancrage** ;
- ancrage initial→Start / final→End du parcours = **règles de gestion** (use cases), pas des contraintes du modèle ;
- badges d'affichage sur les cartes d'état = **blocs d'ancrage**.

---

## Ajustements v1.2 du modèle (séance 14, décision TSC)

- **`Journey_node` non généralisé** : puisque chaque état de relation est **obligatoirement ancré** (`anchor_block_id` requis), il n'est pas nécessaire de le rattacher directement aux parcours. L'appartenance d'un état à un parcours est **dérivée de son bloc d'ancrage** (un état appartient aux mêmes parcours que son bloc d'ancrage), et son rang dans un parcours est le `sequence_order` de ce bloc d'ancrage. Aucun `Journey_node` de type état n'est stocké.
- **Répercussion dans `07_data_model` v2** (FR/EN) : `Journey_node` restauré avec `block_id` seul ; cardinalité `journey_node_card` depuis `Block` uniquement ; description de `Relationship_state` et note d'appartenance dérivée mises à jour en conséquence.

---

## Ajustements v1.3 du modèle (séance 14, décision TSC)

- **`StateAgent` rétabli** (remise en cause de la décision v1.1 « StateAgent supprimé ») : l'association état↔agent existe comme **donnée stockée** { id, state_id, agent_id, dates }, avec unicité du tuple (state_id, agent_id). Elle correspond aux **agents participant à l'état**, consultés et édités via le dialogue **Edit** de l'état — ce qui ouvre les relations à **plus de deux agents** (objectif de la vision macro).
- **Badges ≠ agents** : le badge des cartes d'état reste le **bloc d'ancrage** (indicateur d'ancrage défini ou non) ; les agents participants ne sont pas affichés en badge.
- **Filtre agent dual selon la vue** : vue « Journeys » → agit sur les **participations** (inchangé) ; vue « Relationships » → agit **directement sur `state_agent`** (ne conserve que les séquences d'états contenant au moins un état associé à l'agent filtré).
- **Répercussions** : `07_data_model` v2 (FR/EN) complété (`$defs.StateAgent`, propriété `state_agent` de `Narrative_map`, cardinalité `state_agent_card`, cascades de suppression) ; **SU012 réécrite** dans `01_user_stories-FR/EN.md` (vue Relationships = graphe de cartes d'états reliées par des transitions d'état ; plus de matrice agent × agent ni de panneau de séquence de blocs).
