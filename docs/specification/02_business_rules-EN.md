# Business Rules - Hyperscript

## Document Version
- **Version**: 1.0
- **Date**: 2026-11-09
- **Status**: initial.


---

## 1. Project management and lifecycle

## RG001
- **Description** : A project is a local document (JSON format) containing its metadata, its agents and its narrative maps. The model supports several maps per project; the MVP contains a single one.
- **Classification** : 1. Project management and lifecycle

## RG002
- **Description** : Only one project can be open in the application at any time.
- **Classification** : 1. Project management and lifecycle

## RG003
- **Description** : A newly created project is an unsaved project: it exists in memory but is not associated with any file until the user saves it.
- **Classification** : 1. Project management and lifecycle

## RG004
- **Description** : Each project has a stable identifier, a name, a creation date, a last modification date and a format version.
- **Classification** : 1. Project management and lifecycle

## RG005
- **Description** : Projects saved or opened successfully are added to the recent projects list, ordered from most to least recently opened, with a single occurrence per file and a configured limit; entries whose file is missing, inaccessible or invalid are removed. [Post-MVP: the corresponding menu entry is greyed out in the MVP.]
- **Classification** : 1. Project management and lifecycle

## RG006
- **Description** : The "Save" command is enabled only when the open project is modified; "Save as..." is enabled as soon as a project is open; when no project is open, both are disabled.
- **Classification** : 1. Project management and lifecycle

## RG007
- **Description** : When no project is open, the entries of the Files (Close, Save, Save as...), Edit, Display and Project menus are greyed out. "Export Project..." is enabled as soon as a project is open (TSK42, session 12). "Export Map...", "Import Map...", "Recent Projects", the whole Edit menu and the Zoom submenu remain greyed out even with a project open (post-MVP, TSK42).
- **Classification** : 1. Project management and lifecycle

## RG008
- **Description** : When a project is opened or created, the entries of the Files (Close, Save, Save as...), Display and Project menus are enabled (except the entries greyed out in the MVP, RG007).
- **Classification** : 1. Project management and lifecycle

## RG009
- **Description** : Opening a project replaces the current project only after the selected file has been read and validated successfully; otherwise an error is displayed and the current project remains unchanged. No planoscript project is migrated: such a file is treated as incompatible.
- **Classification** : 1. Project management and lifecycle

## RG010
- **Description** : The application opens a project only if its format version is supported; it migrates no file from another application and never overwrites an original file without an explicit action by the user.
- **Classification** : 1. Project management and lifecycle

## RG011
- **Description** : Saving replaces the existing file only after the new version has been fully and successfully written; on failure, the previously saved file remains usable and the project keeps its modified state; after a successful save, the project's last modification date is updated.
- **Classification** : 1. Project management and lifecycle

## RG012
- **Description** : "Save as..." creates or replaces a file at the chosen location (with confirmation if the file already exists); after a successful save, that file becomes the file associated with the open project, and the previous file is neither renamed nor deleted.
- **Classification** : 1. Project management and lifecycle

## RG013
- **Description** : A new project is named "New project" and contains a narrative map named "Main narrative map", created with a Start block (created automatically) and a default journey (created and activated).
- **Classification** : 1. Project management and lifecycle

## RG014
- **Description** : A project always contains at least one narrative map (in the MVP: exactly one).
- **Classification** : 1. Project management and lifecycle

## RG015
- **Description** : Only one instance of the application can run at a time; if an instance is already running, a new launch exits silently.
- **Classification** : 1. Project management and lifecycle

## RG016
- **Description** : No existing planoscript project is migrated: planoscript files are considered incompatible (RG009).
- **Classification** : 1. Project management and lifecycle

## RG017
- **Description** : File export is out of the MVP scope (only the in-app preview, "Preview" view, is available in the MVP). When available, the reading export generates a standalone folder named after the map (index file + linked pages), in the journey's sequence order independently of the graphical positions, and marks neither the map nor the project as modified; the technical export remains to be defined during the design phase.
- **Classification** : 1. Project management and lifecycle

## 2. Narrative map structure

## RG018
- **Description** : Each narrative map has a stable identifier.
- **Classification** : 2. Narrative map structure

## RG019
- **Description** : Each block, transition, participation, relationship, journey and block-to-journey attachment has an integer identifier unique within its narrative map.
- **Classification** : 2. Narrative map structure

## RG020
- **Description** : The labels of blocks, transitions, participations, relationships, journeys and agents are not subject to uniqueness.
- **Classification** : 2. Narrative map structure

## RG021
- **Description** : A narrative map always contains at least one journey.
- **Classification** : 2. Narrative map structure

## RG022
- **Description** : Deleting a narrative map is irreversible and deletes all its content (blocks, transitions, participations, relationships, journeys, attachments). [Post-MVP: a single map per project.]
- **Classification** : 2. Narrative map structure

## RG023
- **Description** : Deleting a block cascades to its transitions, participations, anchored relationships and journey attachments; an information message is displayed if the block was referenced by other elements.
- **Classification** : 2. Narrative map structure

## RG024
- **Description** : Deleting the last journey of a map is impossible.
- **Classification** : 2. Narrative map structure

## RG025
- **Description** : Each narrative map has one and only one Start block, created automatically when the map is created, never deletable nor duplicable; the "Start" type is offered nowhere else (creation or edition of another block); the Start block never receives an incoming transition.
- **Classification** : 2. Narrative map structure

## RG026
- **Description** : An End block cannot receive any outgoing transition (outgoing degree 0). While editing, a journey may temporarily have no End block (consistency check is out of the MVP).
- **Classification** : 2. Narrative map structure

## RG027
- **Description** : A block can have 0 to n incoming and 0 to n outgoing transitions, within the limits of the types allowed by the chaining matrix (RG028).
- **Classification** : 2. Narrative map structure

## RG028
- **Description** : Chaining through transitions is constrained by the block-type matrix:

  | Source block type | Allowed target block types |
  | --- | --- |
  | Start | Scene, Pivot |
  | Scene | Scene, Pivot, End |
  | Pivot | Condition |
  | Condition | Scene, End |
  | End | — (no outgoing transition) |

  Cycles are allowed (e.g. Scene → Pivot → Condition → the same Scene). While building, a block can have 0 to n incoming and outgoing transitions; in a finalized, consistent map, 1 to n (except Start: 0 incoming; End: 0 outgoing) — this consistency check is out of the MVP. There can be only one transition per ordered pair of blocks.
- **Classification** : 2. Narrative map structure

## RG029
- **Description** : A block's type is chosen at creation and immutable afterwards.
- **Classification** : 2. Narrative map structure

## RG030
- **Description** : A Pivot block can only receive incoming transitions from Start or Scene blocks, and only emit outgoing transitions to Condition blocks (matrix RG028); several Condition blocks from the same Pivot equal an OR.
- **Classification** : 2. Narrative map structure

## RG031
- **Description** : A Condition block can only receive incoming transitions from Pivot blocks, and only emit outgoing transitions to Scene or End blocks (matrix RG028). The structured condition was **removed from the model** session 12 (TSK39 3.2): a Condition block only carries label, note and content. Chaining Condition blocks (Condition → Condition) is not allowed: AND is not expressible; two Condition blocks from the same Pivot equal an OR (RG030).
- **Classification** : 2. Narrative map structure

## RG032
- **Description** : There can be only one participation per (block, agent) pair.
- **Classification** : 2. Narrative map structure

## RG033
- **Description** : Deleting an agent cascades to all its participations and all its relationships, with an information message if the agent was referenced.
- **Classification** : 2. Narrative map structure

## RG034
- **Description** : Deleting a journey reassigns to the default journey the attachments of the blocks that belonged only to it (no orphan block).
- **Classification** : 2. Narrative map structure

## RG035
- **Description** : A relationship is binary (exactly two **distinct** agents — no self-relationship — unordered pair, TSK25), non-directed and typed, and anchored to exactly one block; its type is read from the configuration file value list; there can be only one relationship per (block, agent pair): the link between a block and a relationship is unique (TSC decision, session 06, for the MVP); the Block and Relationship entities remain distinct in the data model, so that a post-MVP evolution can allow several relationships — hence several types — per pair and per block. **Revised session 14 (TSK53)**: the relationship carries a **state** `kind` ∈ {`initial`, `evolution`, `final`} displayed in parentheses after the type (`typ (kind)`) — for each journey the anchor block belongs to: exactly 1 `initial` state, 0..n `evolution` states, 0..1 `final` state (validated on creation/edition); if the anchor block of the `initial` state is deleted, the relationship's first state becomes the first remaining evolution, until manually corrected (RG023 cascade, incoherent maps allowed).
- **Classification** : 2. Narrative map structure

## 3. Journey logic and membership

## RG037
- **Description** : When a narrative map is created, a default journey is automatically created.
- **Classification** : 3. Journey logic and membership

## RG038
- **Description** : journey duplication (FN025) was removed session 12 (TSK39 1.9), so this rule no longer has an object (number kept for traceability).
- **Classification** : 3. Journey logic and membership

## RG039
- **Description** : There is always a default journey, and only one; if the default journey is deleted, the oldest remaining journey becomes the default; if the active journey is deleted, the default journey becomes the active one. **Revised session 14 (TSK53)**: the active journey (`active_journey_id`) is a **session state**, not persisted (always `null` in the project file); re-checking "All journeys" in "Display > Journey" resets the active journey to the default one, without marking the map as modified.
- **Classification** : 3. Journey logic and membership

## RG040
- **Description** : No orphan block: every block belongs to at least one journey; at creation, a block is attached to the active journey if the journey filter is enabled, to the default journey otherwise; a block cannot be removed from its last journey.
- **Classification** : 3. Journey logic and membership

## RG041
- **Description** : Journey membership is derived and never stored: a transition belongs to a journey if and only if both its blocks do; a participation or a relationship belongs to it if and only if its anchor block does.
- **Classification** : 3. Journey logic and membership

## RG042
- **Description** : The journeys a block is attached to are edited through the journey list shown in the block's edit dialog; this list cannot be emptied; the option is disabled when there is only one journey, and for the Start block (RG068).
- **Classification** : 3. Journey logic and membership

## RG043
- **Description** : journey duplication (FN025) was removed session 12 (TSK39 1.9), so this rule no longer has an object (number kept for traceability).
- **Classification** : 3. Journey logic and membership

## RG044
- **Description** : A journey's reading sequence is computed depth-first from the Start block, following only the journey's transitions, branches ordered by increasing transition identifier, cycles memoized, and unreachable blocks given a deterministic rank after the others; each block's rank is recomputed on every graph change and at project load, and is never manually editable.
- **Classification** : 3. Journey logic and membership

## 4. Visualization and interaction

## RG045
- **Description** : Each block's position (x, y) is kept in the graphical metadata associated with the project, between sessions.
- **Classification** : 4. Visualization and interaction

## RG046
- **Description** : Blocks automatically snap to the grid at creation and **on release** of a move (free position while dragging — TSC evolution session 05, TSK24: live snapping caused saccades).
- **Classification** : 4. Visualization and interaction

## RG047
- **Description** : Changing the zoom level, the scroll bar positions or the state of a filter (journey or agent) is not a modification of the map or the project, and is not persisted between sessions **Revised session 14 (TSK53)**: same for the active journey (`active_journey_id`, not persisted, reset to the default journey when the "All journeys" filter is re-checked).
- **Classification** : 4. Visualization and interaction

## RG048
- **Description** : The journey filter displays either all journeys or a single one, in the views bearing on the narrative map ("Journeys", "Relationships" views, "Preview" preview) — it does not apply to the "Agents" view (project-level agents, view decoupled from block participations); it is disabled by default when a project is opened; with the filter active, only the blocks of the journey, the transitions whose two blocks belong to it and the participations/relationships whose anchor block belongs to it remain fully visible — the other elements are dimmed (opacity level set in the configuration) and non-interactive.
- **Classification** : 4. Visualization and interaction

## RG049
- **Description** : In a workspace, only one element is selected at a time; creating or clicking an element selects it and deselects the previous one; a click in the empty area deselects.
- **Classification** : 4. Visualization and interaction

## RG050
- **Description** : A block cannot be created at coordinates overlapping an existing block; its position is automatically adjusted to avoid any overlap.
- **Classification** : 4. Visualization and interaction

## RG051
- **Description** : When a moved block goes beyond the visible part of the workspace, scrolling adjusts to keep the block visible.
- **Classification** : 4. Visualization and interaction

## RG052
- **Description** : A transition's trace must never cross a block that is neither its source nor its target; the transition routing adjusts automatically, without changing block coordinates or project data (graphical adjustment only).
- **Classification** : 4. Visualization and interaction

## RG053
- **Description** : The clickable area of a graphical element (block, transition) is defined by its geometric shape, enlarged beyond the thickness of its stroke.
- **Classification** : 4. Visualization and interaction

## RG054
- **Description** : The notes of blocks and transitions are shown in a tooltip as soon as they are hovered, without delay.
- **Classification** : 4. Visualization and interaction

## RG055
- **Description** : When a context menu opens, the element under the cursor is selected first; the context menu stays aligned with the application menu (same actions and handlers) according to the active view and the current selection. On the empty grid of the Journeys view, the creation entries carry context-menu-specific labels ("New Block", "New Transition") - adopted session 04 (TSK16).
- **Classification** : 4. Visualization and interaction

## RG056
- **Description** : The cross-view navigation focus (including the "Relationships" view) is a temporary visual state: it marks neither the map nor the project as modified and is not persisted.
- **Classification** : 4. Visualization and interaction

## 5. Technical architecture and data model

## RG057
- **Description** : Agents belong to the project, not to the narrative map.
- **Classification** : 5. Technical architecture and data model

## RG058
- **Description** : The interface never modifies the business model directly: every change goes through the application layers (use cases and services).
- **Classification** : 5. Technical architecture and data model

## RG059
- **Description** : No value is hard-coded in the interface: dimensions, colors, default texts and limits come from the application configuration file.
- **Classification** : 5. Technical architecture and data model

## RG060
- **Description** : Graphical representation metadata (block positions, row/column order of the "Relationships" matrix — RG070) are stored in a dedicated file associated with the project and restored on reopening.
- **Classification** : 5. Technical architecture and data model

## RG061
- **Description** : The project is saved in a single structured file (JSON) containing metadata and data, associated with the graphical metadata file.
- **Classification** : 5. Technical architecture and data model

## RG062
- **Description**: The author can at any time designate one of the map's journeys as the default journey; the designation replaces the current default journey and does not change the active journey. There is always only one default journey (RG039).
- **Classification** : 3. Journey logic and membership

## RG063
- **Description** : The agent filter displays, in the views bearing on the narrative map, either all elements or only the blocks the agent participates in, the transitions whose two blocks are thus visible, and the participations/relationships whose anchor block is visible; the other elements are dimmed (same opacity level as the journey filter, set in the configuration) and non-interactive. The agent filter is disabled by default when a project is opened, is not persisted between sessions, marks neither the map nor the project as modified, and does not apply to the "Agents" view.
- **Classification** : 4. Visualization and interaction

## RG064
- **Description** : When a journey filter and an agent filter are active at the same time, an element is fully visible only if it belongs to the filtered journey AND to the visibility induced by the agent (intersection of the two filters).
- **Classification** : 4. Visualization and interaction

## RG065
- **Description** : In the "Agents" view, the workspace has the same dark background as the "Journeys" view but is dressed with dots instead of a grid (spacing, radius and color set in the configuration; purely decorative); agent cards are freely movable in 2D during a move, within the scene limits (no axis lock, no snap while dragging — TSC feedback session 04: continuous snapping made the moves awkward); **on release**, the card is positioned on the nearest cell of an **invisible cell grid** (cell size set in the configuration `agents_view_cell_width`/`agents_view_cell_height`, anchored on the scene origin); if that cell is occupied by another card, the card is placed on the nearest free cell; positions are also cell-anchored at creation and on load (TSC evolution session 05, TSK21); on agent **creation**, the card is placed on the first free cell right of the bounding box of the existing cards (default cell if none) (TSK22); on a **move**, the release cell must lie within the bounding box of the other cards expanded by one cell on each side — the group bounding box can only grow by one cell per move — otherwise the card is pulled back to the nearest free cell in that region (single card: no constraint, free placement) (TSK23).
- **Classification** : 4. Visualization and interaction

## RG066
- **Description** : Each agent of the project is represented in the "Agents" view by a card larger than a block (dimensions set in the configuration), with no ports, displaying label and type; single selection; note in a tooltip on hover; context menu aligned with the application menu (edit, copy, delete, associate with a block). No participation-count badge is shown on the card: participations and relationships are handled in other views.
- **Classification** : 4. Visualization and interaction

## RG067
- **Description** : The positions of the agent cards of the "Agents" view are stored at project level in the graphics metadata directory (project layout file, distinct from the per-map layouts, in accordance with the business data structure: agents belong to the project) and restored on reopening; they carry no business value.
- **Classification** : 5. Technical architecture and data model

## RG068
- **Description** : The Start block belongs to every journey of the narrative map and the author can never change this attachment: when a journey is created, the Start block is automatically attached to it; in the Start block's edit dialog, the journey list is disabled (RG042); deleting a journey never affects it (RG034). Adopted session 06; implementation planned in a dedicated task before TSK20.
- **Classification** : 3. Journey logic and membership

## RG069
- **Description** : In the "Relationships" view, the matrix displays **all the project's agents**, even those with no relationship; cell (A, B) shows the type **and state** (`typ (kind)`) of the A-B pair's current relationship at the selected block — i.e. the relationship anchored to the last block of rank lower than or equal to the selected block's rank **in the reference journey** (active journey if the filter is on, default journey otherwise; fallback: minimum rank across journeys if the selected block does not belong to the reference journey); if this current relationship has state `final` and the selected block is strictly after its anchor block, the cell is **empty** (the relationship is no longer materialized beyond the `final` anchor) — **revised session 14 (TSK53)** (derived data, never stored) — one relationship per (block, pair), hence a single type per cell (RG035) - **upper-triangle matrix** (revised session 10 TSK32: exactly one active cell per pair, row < column); the side panel's block list is ordered top to bottom by **minimum rank across all journeys** (ties by block identifier), restricted to the blocks visible under the active filters (intersection RG064); the default selected block is the Start block (RG068) — when arriving from a block selected in "Journeys", that block if it belongs to the active filter, otherwise the Start (an element outside the filter is not selectable); with the agent filter active, uninvolved agents are dimmed (same opacity as RG063) and creating a relationship involving them is forbidden. Adopted session 06.
- **Classification** : 4. Visualization and interaction

## RG070
- **Description** : In the "Relationships" view, the matrix is an **upper triangle** (revised session 10, TSK32): rows and columns carry the **same agents** with a **single shared order** - initial order alphabetical on the agent's label (ties by identifier); the author moves an agent by dragging its header card (move constrained to the card's axis), which reorders **both the row and the column** together; the order is persisted at project level in the project layout file (`relationships_view_agent_order`, migration of the legacy `relationships_view_row_order`/`column_order` then `relationships_axis_order`, as RG067) and restored on reopening; no business value. The diagonal is disabled (no self-relationship, RG035) and the lower triangle is empty and non-interactive -> **exactly one active cell per agent pair** (row < column). The matrix is a scene of **square cells** (`relationships_view_cell_size_px`); the header cards have the narrative-block rendering (80×40, `block_scene_color` border); the active cell (A, B) materializes the pair's relationship at the selected block as a **Relationship card** (`relationships_view_card_border_color` #E06666 = the Pivot/Condition color, label = `typ (kind)` — revised session 14, TSK53): **right click only** -> context menu (empty cell: pre-filled "New..." pair + current block; filled cell: edit/delete of the relationship + "View in Journeys view"), the context menu being also active on the agent cards. Adopted session 06, revised session 09 (TSK29), **revised session 10 (TSK32)**.
- **Classification** : 4. Visualization and interaction

## RG071
- **Description**: A **relationship state** is typed — the type is read from the list of state types of the configuration file (initial, evolution, pivot, condition, final) — and **anchored to a single narrative block** (anchoring is mandatory). **0 to n agents** of the project participate in a state, with **uniqueness of the (state, agent) pair**: the same agent can appear only once on a given state. A relationship between agents is the **chain of its states** linked by state transitions (RG073).
- **Classification** : 2. Narrative map structure

## RG072
- **Description**: The anchoring of a relationship state depends on its type: an **initial** state is anchored to the map's **Start** block (unique, RG068); a **final** state is anchored to the **End** block of the relevant journey; for the other state types (evolution, pivot, condition), the anchoring rule will be specified later. These constraints are enforced on creation and on edit, in the edit dialog.
- **Classification** : 2. Narrative map structure

## RG073
- **Description**: A **transition between relationship states** is directed (source state → target state) and carries a note; there can be only one transition for an ordered pair of states (source, target). Deleting a state cascades to its transitions (RG076).
- **Classification** : 2. Narrative map structure

## RG074
- **Description**: The graph of relationship states may **branch at pivot/condition states** (several outgoing transitions allowed), but the **state sequence of a given journey is linear and cycle-free**: creating a transition that would create a cycle in a journey's state sequence is refused. The divergence of evolution between journeys comes from these branches.
- **Classification** : 3. Journey logic and membership

## RG075
- **Description**: Journey membership is **derived**: a **relationship state** belongs to a journey iff its **anchor block** does; a **transition between states** belongs to a journey iff the **anchor blocks of its two states** do.
- **Classification** : 3. Journey logic and membership

## RG076
- **Description**: Deletion cascades (complement to RG023): deleting an **agent** deletes its participations and its participations in relationship states; deleting a **block** deletes its transitions, its participations, the **relationship states anchored to it** and its journey nodes; deleting a **relationship state** deletes its **state transitions** and its agent participations; deleting a **transition between blocks** deletes the journey nodes referencing it. The application allows the resulting incoherent maps.
- **Classification** : 2. Narrative map structure
