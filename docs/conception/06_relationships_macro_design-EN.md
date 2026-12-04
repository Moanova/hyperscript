# Design — Macro-design of the relationship management mechanism ("Relationships" view and agent-agent relationships)

Document initialized for task **TSK54** (macro-design of the new relationship management mechanism, analysis mode — documentation deliverables only).

## Goal

Find **all references to "Relationships"** in `docs/conception/` and `docs/specification/` (excluding this document) to form the documentary basis of the redesign (TSK53 showed in testing that the current mechanism, `kind` states included, must be rethought end to end).

## Method

Exhaustive review of both folders (line-by-line search for "Relationships"): **86 referencing lines in 16 files**, listed below (`file:line — extract`).

## Hot spots identified

- **Business rules**: RG035 (block/pair uniqueness + `kind`), RG069 (matrix, derived state), RG070 (triangle, axis order), RG048 (filter), RG055 (context menu), RG060 (layouts) — `02_business_rules-*`.
- **Features**: FN034 (relationship CRUD), FN036 ("Relationships" view), FN029 (filter), FN032 (cross-navigation), FN033 (Preview) — `03_features-*`.
- **User stories**: SU011 (relationships), SU012 ("Relationships" view) — `01_user_stories-*`.
- **Interface**: `04_interface-*` §6 (view mockup), tabs, shared side panel.
- **Menu**: `05_menu-*.yaml` — `Project > Relationships`, `Display`, context menus, named views.
- **Design**: `03_conception-*` (§3 workspace), `04_relationships_matrix-*` (matrix-dedicated document), `05_preview-*` (relationship rendering).

## Exhaustive reference list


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

## First TSC feedback on the macro vision (session 14, 2026-12-04)

**Proposed vision**: treat relationships like blocks — a linear chain of **relationship states** (initial → … → final) linked by transitions, each state anchored to one or more narrative blocks; graphical representation identical to journeys (state cards + anchor badges + transitions); no more "Relationships" matrix, no "Block Sequence" under the agent filter. Initial/final states mark the anchor to the first/last blocks of the journeys, not the semantic beginning/end of the relationship. A state can belong to several journeys, with branches (pivot/condition states), so relationships can evolve differently per journey. Relationships may involve more than two agents.

### Overall coherence — strengths

1. **Strong alignment with the existing model**: blocks = nodes + transitions (RG028 type matrix), journeys = sequences (RG044, `journey_node.sequence_order`), participations = badges on blocks. Making relationship states "nodes of a second graph" reuses exactly these mechanisms: `BaseGraphicsWorkspace` (TSK47, `src/ui/views/base_workspace.py:38`), `BaseNode`/`Connection`, journey/transition use cases, layout persistence (RG060), filters (FN029/RG048).
2. **The initial/final anchoring to first/last journey blocks fits RG068** (the Start block belongs to all journeys) and avoids inventing a clock: rank stays `sequence_order`.
3. **Multi-agent is natural**: "participations" become "agents of a relationship state" — the concept already exists (`Participation` agent↔block), to be transposed agent↔state.
4. **Real UI simplification**: the matrix (RG069/RG070) and the Block Sequence go away; one graphical mechanism (the "Journeys" one) instead of two.

### Difficulties to anticipate

1. **Two graphs, one cross-anchor**: a relationship state anchored to a narrative block (anchor badge) and a block able to anchor several states — cross-navigation to redefine (FN032 equivalent), risk of confusion between the Start block and the initial state.
2. **Data model to rework**: new entity (relationship state) + state transitions + journey attachment (generalize `journey_node` or create `relationship_state_node`) + agent badges on states. Vocabulary to reconcile: `initial/evolution/final` (TSK53) vs `pivot/condition` (vision) vs block types (Start/Scene/Pivot/Condition/End).
3. **State chaining matrix** (RG028 equivalent) to define; cycles allowed as for journeys?
4. **Migration of existing projects**: relationships (block, pair, typ, kind) → states (one relationship = one state anchored to its block, kind → state type).
5. **Preview / export**: the current per-anchor-block relationship rendering must be reworked (journey state sequence; the history is the sequence itself).
6. **Filters**: the new "relationship states" view must take part in the journey filter (FN029); the agent filter (FN039) changes meaning (no more Block Sequence).
7. **Uniqueness to redefine**: RG035 (block, pair) disappears — new rule, e.g. one anchored state per block, or multiple badges allowed?
8. **Heavy workstream**: model + JSON + migration + use cases + new view (tab +1, menus, context menus, snap) + specs + tests — to be split into tasks; TSK52 (split `main_window.py`) would be a useful prerequisite.

### Open questions for next steps

- (a) Is a relationship state a type among {initial, pivot, condition, evolution, final}, or a reuse of block types?
- (b) Is a state's anchor to a narrative block unique (one badge per block) or multiple?
- (c) Is the "relationship states" view a separate tab or an overlay of "Journeys"?
- (d) What happens to SU012/FN036 (matrix view) — replaced by a dedicated FN?

---

## TSC decisions (session 14, 2026-12-04) — macro vision

- **Separate rules**: the relationship mechanism rules will be sensibly different from the narrative-block ones (RG068 **not** shared between the two).
- **Semantics**: chosen to avoid confusion as much as possible.
- **First redesign task**: the **data model** rework.
- **State chaining**: strictly **linear, no cycles** (unless detailed design later revisits this decision).
- **Migration of existing projects**: **ignored**.
- **Preview**: the preview view may be **disabled** until the new mechanism is fully operational.
- **State types**: specific to **State** entities (they existed in a planoscript version, removed because the model then did not meet the need).
- **Anchoring to blocks**: each **initial** state is anchored to one and only one block, the **Start** block; each **final** state is anchored to the **End** block of the journey it is attached to; for other states, to be decided later.
- **View**: visualization and management stay in the **Relationships** view, fully reworked (same look as the Journeys view).
- **Specs**: SU012 and FN036 to be **rewritten**.

### Answers to the open questions (session 14)

- **Meaning shift of the agent filter (FN039)**: today, under the agent filter, the fully visible elements are the blocks the agent participates in, the transitions between visible blocks, and the **participations/relationships whose anchor block is visible** (FN039/RG063); in the "Relationships" view, uninvolved agents are dimmed, creating a relationship about them is forbidden (RG069) and the panel lists the blocks (Block Sequence). **With the new mechanism** (no matrix, no Block Sequence under the agent filter): the agent filter applies directly to the **relationship states the agent is attached to** (agent badge on the state) in the reworked Relationships view — only those states, their transitions and their anchor blocks stay visible. In "Journeys"/Preview it keeps applying to blocks via direct participations; to be decided: does a block also stay visible via an anchored relationship state the agent participates in?
- **Reminder on RG035 (uniqueness)**: a relationship is binary (two **distinct** agents, unordered pair stored sorted), typed (config list), anchored to exactly one block, and there can be **only one relationship per (block, agent pair)**. **With the new mechanism, RG035 disappears**, replaced by the state rules (initial anchored to Start, final to the journey's End, linear chaining without cycles).

---

## Data model proposal v1 (session 14, TSK54) — replacing `Relationship`

**Principle**: a relationship = a **linear chain of states** (no cycles), each state anchored to a narrative block and attached to one or more journeys — like blocks, but with its own rules (RG068 not shared).

### Schema (cardinalities)

```
Project 1───* NarrativeMap 1───* Block            (unchanged)
                     │
                     ├── 1───* Journey 1───* Journey_node (block_id)   (unchanged)
                     │
                     ├── 1───* RelationshipState      (new — replaces Relationship)
                     │        │ *───0..1 Block      (anchor_block_id: initial→Start, final→End of the journey, others TBD)
                     │        │ *───* Agent via StateAgent (state_id, agent_id)
                     │        │ *───* Journey via StateJourney (state_id, journey_id, sequence_order)
                     │        │ 1───0..1 outgoing StateTransition (linear chain: ≤1 in, ≤1 out)
                     │        │ (option) *───1 Relationship shell (relationship_id) if the aggregate is kept
                     │
                     └── 1───* StateTransition (from_state_id → to_state_id, note, dates)
```

### Proposed entities

| Entity | Fields | Replaces / notes |
|---|---|---|
| `RelationshipState` | id, lb, typ (State-specific type, config list `state_types`), anchor_block_id, note, content, dates | replaces `Relationship`; typ ∈ State types (initial/pivot/condition/evolution/final — vocabulary TBD) |
| `StateAgent` | id, state_id, agent_id, note?, dates | participation transposed agent↔state (multi-agent); (state_id, agent_id) uniqueness to validate |
| `StateJourney` | id, state_id, journey_id, sequence_order, dates | `Journey_node` analogue for states (or generalize `Journey_node` with entity_type/entity_id) |
| `StateTransition` | id, from_state_id, to_state_id, note, dates | strictly linear chain, no cycles: each state has ≤1 incoming and ≤1 outgoing transition |
| `Relationship` (optional shell) | id, lb, dates + `relationship_id` on each state | the "relationship" aggregate = the chain; to validate (stored or derived) |

### Key cardinalities

- NarrativeMap 1 — * RelationshipState ; Block 1 — 0..* RelationshipState (anchor; initial→Start unique, final→End of the attached journey) ;
- RelationshipState * — * Agent (via StateAgent) ; RelationshipState * — * Journey (via StateJourney, with rank `sequence_order`) ;
- StateTransition : from 1 — 1 to (linear chain, ≤1 each side) ;
- old `Relationship` (binary pair + typ + block + kind) **removed** ; migration ignored (TSC decision).

### Points to decide next

- (a) Keep a `Relationship` shell aggregate (with `relationship_id`) or is a relationship a derived chain?
- (b) Anchoring of non-initial/final states: one block or several?
- (c) Dedicated `StateJourney` or generalized `Journey_node` (entity_type)?
- (d) State type vocabulary (`state_types` in config): {initial, evolution, pivot, condition, final}?
- (e) (state, agent) uniqueness in `StateAgent`; can a state link 0 agents?
- (f) Linear chaining forbids branching: pivot/condition states remain links in the chain (per-journey divergence comes from distinct chains per journey, not from branching) — to confirm.

---

## TSC answers and data model v1 adjustments (session 14)

### 1. `Relationship` shell removed (agreed)

The `Relationship` entity no longer exists: **a relationship = the state chain, derived** (no stored aggregate). Model v1 amended accordingly: no `relationship_id`, no `Relationship` entity.

### 2. Attaching states to journeys (agreed in v1.1, **overturned in v1.2** — see dedicated section below)

Why I had proposed `StateJourney`: mere analogy. But **reusing `Journey_node`, generalized**, is better: a single attachment + rank + filter mechanism (RG041 derived membership, RG044 sequence, FN029 journey filter). Proposal: generalize `Journey_node` with `entity_type` (`block` | `state`) + `entity_id` (replacing `block_id`), or keep `block_id` nullable + `state_id` nullable.

**Overturned in v1.2**: since every relationship state is **mandatorily anchored** (`anchor_block_id` required), a state's membership in a journey is **derived from its anchor block** — `Journey_node` remains **not generalized** (v1.2 decision, section below).

### 3. Anchoring by state type → business rules (agreed)

The anchoring (initial→Start, final→End of the journey) is **not a model constraint** but a **business rule** to implement in the use cases (like RG068 for blocks, but not shared).

### 4. Vocabulary comparison: proposed state types vs existing block types (Journeys)

| | Narrative blocks (existing) | Relationship states (proposed) |
|---|---|---|
| Types | `Start`, `Scene`, `Pivot`, `Condition`, `End` (config) | `initial`, `evolution`, `pivot`, `condition`, `final` (config `state_types`) |
| Role of first/last | Start = start of the map, attached to **all** journeys (RG068); End = end | initial/final = **anchor** to the journeys' Start/End blocks, not the semantic beginning/end of the relationship |
| Chaining | RG028 matrix (branching allowed: Pivot/Condition have 0..n outputs) | strictly linear **per journey**: a journey's state sequence has no cycle (see §6) |
| Uniqueness | one Start per map (RG068); (block, agent) uniqueness for participations | one initial anchored to Start; one final anchored to the attached journey's End (business rules) |
| Sequence | `sequence_order` per journey (RG044) | derived from the anchor block's rank in the journey |

Mapping: `initial`↔`Start`, `final`↔`End`, `pivot`/`condition` shared, `evolution`↔`Scene` (neutral link of the chain).

### 5. (state, agent) uniqueness — explanation

In `StateAgent` (state_id, agent_id), the question was: can the same agent appear **twice** on the same state? By analogy with the existing rule — "one participation per (block, agent)" (design 03 §uniqueness) — the rule would be **one `StateAgent` entry per (state_id, agent_id)**, otherwise the state would show two identical badges for the same agent. A business rule to validate, not a model field.

### 6. Linearity of state sequences — explanation and point to clarify

The decision "strictly linear, no cycles" can be read two ways:
- **(A) Global chain graph**: each state has ≤1 incoming and ≤1 outgoing transition, globally. Then a state shared by two journeys cannot diverge: both journeys see the **same** evolution. This contradicts "different evolutions per journey" as soon as the initial state (anchored to the shared Start) is shared.
- **(B) Linear per journey** (like blocks, RG028/RG041/RG044): the state graph may branch at pivot/condition states, but the **state sequence of a given journey is linear and cycle-free**; divergence between journeys comes from the branches (a pivot state has several outputs, each journey follows one). This is consistent with "different evolutions per journey" and with reusing the Journey_node mechanism.

**Recommendation**: keep **(B)**, consistent with the initial vision and the block mechanism. To be confirmed by TSC.

---

## Model v1.1 adjustments (session 14, TSC decisions)

- **`state_types` vocabulary agreed**: {`initial`, `evolution`, `pivot`, `condition`, `final`} (block mapping: initial↔Start, final↔End, evolution↔Scene, pivot/condition shared).
- **`StateAgent` removed**: the (state_id, agent_id) tuple uniqueness was self-evident (relation-entity key), and above all **state badges carry the anchor blocks, not the agents** — visually, a state card shows **narrative block** badges (like the participation badges on Journeys blocks, transposed). Consequence: the agents involved in a relationship are read through the anchor blocks and their participations; model v1 has no agent↔state entity — **overturned in v1.3** (`StateAgent` restored, see section below).
- **Linearity: reading (B) agreed** — linear **per journey**: the state graph may branch at pivot/condition states, a journey's state sequence is linear and cycle-free (consistent with RG028/RG041/RG044).

### Model v1.1 (summary)

- `RelationshipState` { id, lb, typ ∈ `state_types`, anchor_block_id, note, content, dates } — replaces `Relationship` (removed, migration ignored) ;
- `StateTransition` { id, from_state_id, to_state_id, note, dates } — branching allowed at pivot/condition, linear cycle-free sequence per journey ;
- `Journey_node` **unchanged** (v1.2): no direct attachment of states to journeys — a state's membership and rank in a journey are **derived from its anchor block** ;
- initial→Start / final→End anchoring = **business rules** (use cases), not model constraints ;
- badges displayed on state cards = **anchor blocks**.

---

## Model v1.2 adjustments (session 14, TSC decision)

- **`Journey_node` not generalized**: since every relationship state is **mandatorily anchored** (`anchor_block_id` required), there is no need to attach it directly to journeys. A state's membership in a journey is **derived from its anchor block** (a state belongs to the same journeys as its anchor block), and its rank in a journey is that anchor block's `sequence_order`. No state-type `Journey_node` is stored.
- **Ripple effect in `07_data_model` v2** (FR/EN): `Journey_node` restored with `block_id` only; `journey_node_card` cardinality from `Block` only; `Relationship_state` description and derived-membership note updated accordingly.

---

## Model v1.3 adjustments (session 14, TSC decision)

- **`StateAgent` restored** (overturns the v1.1 "StateAgent removed" decision): the state↔agent association exists as **stored data** { id, state_id, agent_id, dates }, with uniqueness of the (state_id, agent_id) tuple. It holds the **agents participating in the state**, viewed and edited via the state's **Edit** dialog — which opens relationships to **more than two agents** (goal of the macro vision).
- **Badges ≠ agents**: the state card badge remains the **anchor block** (whether the anchor is set or not); participating agents are not shown as badges.
- **Agent filter, dual depending on the view**: "Journeys" view → acts on **participations** (unchanged); "Relationships" view → acts **directly on `state_agent`** (keeps only state sequences containing at least one state associated with the filtered agent).
- **Ripple effects**: `07_data_model` v2 (FR/EN) extended (`$defs.StateAgent`, `state_agent` property of `Narrative_map`, `state_agent_card` cardinality, deletion cascades); **SU012 rewritten** in `01_user_stories-FR/EN.md` (Relationships view = graph of state cards connected by state transitions; no more agent × agent matrix nor block sequence panel).
