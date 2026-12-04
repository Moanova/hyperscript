# Hyperscript ::: User Stories

## Document Version
- **Version**: 1.0
- **Date**: 2026-11-09
- **Status**: initial.

---

## SU001: Manage a Narrative Project
- **Description**: As an author, I can create, open, save, rename and close a narrative project in order to group, retrieve and continue working on my narrative map.
- **Details**:
    - A project is a local document containing the project metadata, the agents and one or more narrative maps.
    - Only one project can be open in the application at any time.
    - A newly created project is an unsaved project: it exists in memory but is not associated with any file until the user saves it.
    - Each project has a stable identifier, a name, a creation date and a last modification date.
    - The file path is an application state; it is not portable business data of the project.
    - A new project is named "New project" and contains a narrative map named "Main narrative map".
- **Acceptance criteria**:
    - The user can create a project from the menu, a keyboard shortcut or the welcome message.
    - The user can open a valid project file from the file system; in case of an invalid, incompatible or unreadable file, the application shows a clear error and keeps the current project unchanged.
    - The user can save an unsaved project by choosing a name and a location; save the changes of a project already associated with a file without a new dialog; save a copy under another name or location (the copy becomes the current project).
    - The user can close a project; if the project is modified upon closing, opening, creating or exiting, the application offers "Save", "Don't save", "Cancel".
    - A saved project is added to the recent projects list, which respects the configured limit and removes files that no longer exist.
- **MVP scope**:
    - Each project contains a single narrative map.
    - No migration of existing planoscript projects.


## SU002: Manage a Narrative Map
- **Description**: As an author, I can name and edit the content of my project's narrative map in order to define my story.
- **Details**:
    - A narrative map belongs to one and only one project; it has a stable identifier, a name, a creation date and a last modification date.
    - A project always contains at least one narrative map.
    - A map is considered modified when the user adds, modifies or deletes a block, a transition, a participation or a relationship, or changes the position of a block in the workspace.
    - Changing the scroll bars position is not a map modification.
- **Acceptance criteria**:
    - The user can rename the map by directly editing its label or via an edit dialog.
    - Any modification updates the last modification date of the map and of the project.
- **MVP scope**:
    - A single narrative map per project: creating, duplicating, deleting, navigating between maps and importing/exchanging a map between projects are not available. Only renaming and editing the content are functional ("Files › Import Map..." stays greyed out, post-MVP; the reading HTML export is done via "Files › Export Project...", TSK42 session 12; the in-app preview, "Preview" view (SU010), is part of the minimal MVP).


## SU003: Manage a Narrative Block
- **Description**: As an author, I can create, name, move, edit or delete a narrative block in order to define the content of the sequences of my story.
- **Details**:
    - The narrative block is the story unit of the narrative map. Its type — Start, Scene, Pivot, Condition or End — is chosen at creation and immutable afterwards; each type has a specific visual rendering.
    - Each block has an identifier unique within the map, a label (not subject to uniqueness), a note and a narrative content.
    - Each block has two ports, incoming and outgoing, intended for creating transitions.
    - Each block can be moved in the workspace but not resized; it automatically snaps to the grid at creation and on release of a move; its position is kept between sessions.
    - When a narrative map is created, a single Start block is created automatically.
    - An End block cannot have an outgoing transition.
    - A Pivot block can only receive incoming transitions from Start or Scene blocks and only emit outgoing transitions to Condition blocks; several Condition blocks from the same Pivot equal an OR.
    - A Condition block can only receive incoming transitions from Pivot blocks and only emit outgoing transitions to Scene or End blocks; it carries a structured condition: kind (choice / artefact / skill / flag), optional reference to an Artefact agent, label. Two Condition blocks from the same Pivot equal an OR (chaining Condition blocks, Condition → Condition, is not allowed).
    - Attachment to journeys: blocks (not transitions) are attached to journeys. No orphan block: every block belongs to at least one journey; every newly created block is attached to the active journey if the journey filter is enabled, to the default journey otherwise; a block cannot be removed from its last journey.
    - Deleting a block cascades to its transitions, participations, anchored relationships and journey attachments.
- **Acceptance criteria**:
    - The user can create a block from the main menu or the context menu, choosing its type; the block is attached to the active journey if the journey filter is enabled, to the default journey otherwise, and positioned on the grid at the designated location.
    - The user can duplicate a block (copy with a distinct name and a new identifier, attached to the active journey if the journey filter is enabled, to the default journey otherwise).
    - The user can edit the editable attributes of a block via an edit dialog.
    - The user can delete a block with confirmation; the deletion cascades as described above.
    - The user can move a block by drag-and-drop (mouse, stylus or touch) with grid snapping on release of the move.
    - Any creation, duplication, modification, move or deletion of a block marks the map, and therefore the project, as modified.
- **MVP scope**:
    - No toolbar: actions are handled through menus only.


## SU004: Manage a Transition Between Blocks
- **Description**: As an author, I can create, annotate, edit or delete a transition between two blocks in order to define the sequences of my story.
- **Details**:
    - A transition is directed from a source block to a target block; chaining is constrained by the block-type matrix: Start → Scene or Pivot; Scene → Scene, Pivot or End; Pivot → Condition; Condition → Scene or End; End → none. Cycles remain allowed (e.g. Scene → Pivot → Condition → the same Scene).
    - There can be only one transition per ordered pair of blocks.
    - A transition carries a text note, shown in a tooltip on hover. It carries no condition: the structured condition is carried by the Condition block.
    - Derived journey membership: a transition belongs to a journey if and only if both its blocks belong to it.
    - Deleting a transition removes no journey attachment (journey membership is derived from the blocks, RG041); it is independent of block deletion, except for the cascade defined in SU003.
- **Acceptance criteria**:
    - The user can start creating a transition from the "Project" menu or the context menu: select the source block, a temporary trace follows the cursor until the click on the target block's port.
    - The application prevents creating a duplicate transition between two blocks already linked, as well as any transition between two block types whose chaining is not allowed.
    - The user can annotate a transition with free text via an edit dialog.
    - The user can delete a transition with prior confirmation.
    - Any creation, modification or deletion of a transition marks the map, and therefore the project, as modified.
- **MVP scope**:
    - No toolbar: menu actions only.


## SU005: Manage a Journey
- **Description**: As an author, I can create, name, describe, duplicate, activate, set as default or delete a journey in order to define the alternative threads of my story.
- **Details**:
    - A journey belongs to a narrative map; it has an identifier unique within the map, plus an editable label and note.
    - Each map always contains at least one journey; when the map is created, an initial journey is created, activated and given a default name.
    - Blocks are attached to journeys; a block can belong to several journeys. The journey membership of a transition is derived from its two blocks; that of a participation or a relationship is derived from its anchor block.
    - When a new journey is created, it is not activated: the active journey remains unchanged (if the journey filter is disabled, all journeys are active).
    - Every newly created block is attached to the active journey if the journey filter is enabled, to the default journey otherwise.
    - Deleting the last journey of a map is impossible; the application shows an explanatory message.
    - The reading sequence of a journey is computed depth-first from the Start block (it is used for the preview and the export).
- **Acceptance criteria**:
    - The user can create a journey from the "Project" menu; the active journey remains unchanged.
    - The user can rename a journey and edit its note via an edit dialog.
    - The user can duplicate a journey (distinct name, new identifier; the block attachments of the source journey are copied).
    - The user can activate a journey by selecting it in the journey list or from the "Project" menu.
    - The user can set the default journey at any time from the "Project › Journeys › Set as Default..." menu; there is only one default journey, and the designation replaces the current default journey.
    - The user can delete a journey with prior confirmation, except if it is the last one; if the deleted journey was the default one, the oldest remaining journey becomes the default.
    - The user can change the journeys a block is attached to, without being able to remove it from its last journey.
    - Any operation on a journey marks the map, and therefore the project, as modified.
- **MVP scope**:
    - No journey consistency check (dead ends, unfinished branches, single-branch Pivot, unreachable End): post-MVP feature.
    - No toolbar: menu actions only.


## SU006: Visualize the Narrative Map (view "Journeys")
- **Description**: As an author, I can visualize and navigate in the workspace of the narrative map — the "Journeys" view, graph of blocks and their transitions — in order to consult, structure and validate my story.
- **Details**:
    - The workspace is virtually unlimited; navigation is done with horizontal and vertical scroll bars; the alignment grid is always visible and active.
    - A journey filter allows displaying either all journeys or a selected journey; visibility follows derived membership (blocks of the journey, transitions whose two blocks belong to the journey, participations and relationships whose anchor block belongs to the journey). An agent filter (Display > Agent, FN039) displays only the blocks an agent participates in; when both filters are active, the intersection applies (RG064). No filter applies to the "Agents" view (project-level agents).
    - The scroll bars position is not business data and is not kept between sessions.
    - Zoom is to be defined during the design phase.
- **Acceptance criteria**:
    - The application adapts to the window size without loss of functionality (minimum size 1280×720).
    - The user can navigate in the workspace with the scroll bars; the application remains stable over a 10,000×10,000 pixels workspace and responsive (no perceptible latency) for a map containing up to 100 blocks.
    - If the journey filter is active, the user can switch from one journey to another via the journey list or the "Project" menu; the display updates instantly.
    - The displayed blocks and transitions are rendered according to their saved coordinates and graphical representation.
    - Moving the scroll bars does not mark the map as modified.
- **MVP scope**:
    - No toolbars.
    - View scope not decided beyond the minimum: "Journeys" view and "Preview" view (SU010).
    - The application exclusively targets Windows PCs.
    - Zoom is to be defined during the design phase.


## SU007: Export the Narrative Map
- **Description**: As an author, I can export my narrative map as a standalone HTML document, readable in a standard browser, in order to validate my story and share it with my team.
- **Details**:
    - The reading export is a standalone document: no server, no Internet connection, no external dependency.
    - It generates a folder named after the project, containing `index.html` (hypertext links to every journey page and to the agents page) and all the pages needed for hypertext navigation: one page per journey (`journey-<id>.html`), an agents page (`agents.html`) and a shared stylesheet (`style.css`, referenced relatively - standalone offline document) (revised session 12, TSK42).
    - The reading order is the reading sequence of the journey (computed from the Start block), independent of the graphical positions.
    - Per block, the export renders: label as a paragraph title and content as body text (label only if the content is empty); transitions are rendered inline; **the participating agents under the content, line prefixed "Participations:"**; **agent relationships listed under their anchor block, each line prefixed "Relationships:"** (TSK39 4.1/4.2, labels TSK41 session 12).
    - Each reading page offers a link back to the index.
    - The export operation marks neither the map nor the project as modified.
- **Acceptance criteria**:
    - The user can launch the export from the "Files" menu ("Files › Export Project...", TSK42 session 12).
    - The generated document displays correctly in standard browsers (Chrome, Firefox, Edge) without an Internet connection.
    - An intermediate page lists the journeys of the map; clicking a journey displays the complete linear reading of its sequence.
- **MVP scope**:
    - The reading HTML export is done via the "Files › Export Project..." entry (TSK42, session 12); the "Files › Export Map..." and "Files › Import Map..." entries stay greyed out until further notice.
    - Map import (SU002) and JSON exchange of maps/agents between projects remain **out of scope (post-MVP)**.


## SU008: Manage agent-block Participations
- **Description**: As an author, I can associate an agent with one or more blocks, and conversely associate a block with one or more agents, in order to define who takes part in each step of my story.
- **Details**:
    - An agent is a project-level element, of type Character or Artefact. A block belongs to a narrative map. A participation links an agent to a block.
    - A participation is non-oriented; there can be only one per (agent, block) pair.
    - Derived journey membership: a participation belongs to a journey if and only if its block belongs to it.
    - Two persistent entry points: the context menu of a block in the "Journeys" view ("Add Participation") and the "Project > Agents > Add Participation" entry (normalized label session 12, TSK39 1.3), plus the "Agents" list of the block edit dialog (TSK39 3.1) — checking associates, unchecking dissociates; both entry points modify the same data and are immediately reflected in each other.
    - The participating agents of a block are represented by badges displayed on the block in the "Journeys" view.
    - Deleting an agent or a block cascades to its participations.
- **Acceptance criteria**:
    - The user can associate an agent with a block from the block's context menu in the "Journeys" view, or from the agents view; the user can dissociate from either entry point.
    - The user can create a new agent from the association dialog and associate it immediately with the current block.
    - The application prevents a duplicate participation between an agent and a block.
    - Participations modified from one view are immediately visible in the other.
    - Any agent participating in at least one block is visible as a badge on that block in the "Journeys" view.
    - Any association, dissociation or agent creation marks the map, and therefore the project, as modified.
- **MVP scope**:
    - Participations are part of the MVP.
    - The note carried by a participation is not editable in the MVP.


## SU009: Manage the agents view — re-designed session 04
- **Description**: As an author, I can visualize the project's agents in a second dedicated workspace, as freely movable cards (position forced onto a cell of an invisible grid on drag release), in order to manage the agents independently from the block graph.
- **Status**: adopted session 04 (TSK19b).
- **Details**:
    - Agents being project-level, the "Agents" view is decoupled from block participations; the filters (journey, agent) do not apply to it (RG048/RG063).
    - Same dark background as the "Journeys" view, but dressed with anchor dots instead of a grid (RG065); each agent is a card larger than a block, with no ports, displaying label and type, note in a tooltip on hover (RG066); no participation-count badge on the card — participations and relationships are handled in other views.
    - Single selection; context menu aligned with the application menu (edit, copy, delete, associate with a block).
    - Card positions are persisted at project level in the graphics metadata, with no business value (RG067).


## SU010: View the reading preview (the "Preview" view)
- **Description**: As an author, I can visualize in the application a reading preview of my narrative map (the "Preview" view), in order to validate my story before sharing it.
- **Status**: design adopted (TSK37, session 11) — see `docs/conception/05_preview-EN.md`.
- **Behavior**:
    - The "Preview" view (renamed from "Export": view, View menu, code objects and script names) is part of the minimal MVP scope.
    - Read-only preview; internal hypertext links within the document (anchors with passive scroll only, no effect on the application state); regenerated on each switch to the view **and** after each model change when the view is already active; never in the background.
    - Rendering is dynamic according to the active filters (Journey and/or Agent — RG048/RG063/RG064; RG047 unchanged: disabled on open, not persisted, marks nothing modified); the filter side panel is part of the view (same version as the "Journeys" view).
    - Rendered sections: a) project (`lb`); b) agent list, links to g); c) map (`lb`); d) journey list, links to e); e) journey: sequence of blocks from Start (RG044 order), each block with `lb`, `typ`, `content`, note as a tooltip on hover, then under each block the relationships anchored on it (labels of agents 1 and 2, `typ`, `content`, note as a tooltip) — the "state of relationships" is thus rendered under each anchor block, with no separate final section; f) orphans: blocks with no incoming nor outgoing transition; g) project agents (`lb`, `typ`, `content`, note as a tooltip).
    - Incomplete journeys: after the flow from Start, the branches not connected to Start are rendered, marked (no block of the journey is omitted — RG044 fallback).
    - Viewing the preview and applying filters mark neither the map nor the project as modified.
    - File export (SU007/FN013, "Files > Export Map...") remains out of the MVP and greyed out; the coexistence "Preview" (in-app view) / "Export Map" (file, post-MVP) is assumed.


## SU011: Manage a Relationship State
- **Description**: As an author, I can create, annotate, edit or delete a **relationship state** — one link of a relationship between agents — defined by a label, a state type, a note, content, an anchor block and the agents participating in it, in order to follow how relationships evolve along the story.
- **Details**:
    - A relationship between agents is the **chain of its states**; it may involve **several agents** — the agents participating in a state are chosen at creation and editable on update.
    - The **state type** is read from the configured list of state types: initial, evolution, pivot, condition, final.
    - The state is **mandatorily anchored to a single narrative block**; depending on the state type (business rules): the initial state is anchored to the map's Start block, the final state to the End block of the relevant journey; anchoring of the other state types will be decided later.
    - **Derived journey membership**: a state belongs to a journey iff its anchor block does.
    - Deleting an agent deletes its participations in relationship states; deleting a block cascades to the states anchored to it and their transitions.
    - Any creation, modification or deletion of a state marks the map, and therefore the project, as modified.
- **Acceptance criteria**:
    - The user can create a state from the "Project" menu or the context menu of the "Relationships" view: choice of state type, anchor block, participating agents, and entry of label, note and content.
    - The user can edit a state (type, anchor block, participating agents, label, note, content) via an edit dialog.
    - The user can delete a state with prior confirmation.
    - The application enforces the anchoring rules by state type (initial → Start block, final → End block of the journey).
- **MVP scope**:
    - Relationship states (model + configured state type list) are part of the MVP.
    - The dedicated view (SU012) is initialized separately.


## SU013: Manage a Transition Between Relationship States
- **Description**: As an author, I can create, annotate, edit or delete a **transition between two relationship states**, in order to build each relationship's initial → … → final chain.
- **Details**:
    - The transition is directed (source state → target state); branching is allowed at pivot/condition states, but the **state sequence of a given journey is linear and cycle-free**.
    - Deleting a state cascades to its transitions.
    - Any creation, modification or deletion of a transition marks the map, and therefore the project, as modified.
- **Acceptance criteria**:
    - The user can create a transition from the "Project" menu or the context menu of the "Relationships" view: choice of source and target states, entry of a note.
    - The user can edit a transition via an edit dialog.
    - The user can delete a transition with prior confirmation.
    - The application prevents creating a cycle in a journey's state sequence.
- **MVP scope**: transitions between relationship states are part of the MVP.


## SU012: View the "Relationships" view
- **Description**: As an author, I can view the narrative map's relationship states in a dedicated workspace as cards connected by state transitions — just as the "Journeys" view shows narrative blocks connected by transitions — each card displaying its anchor block as a badge, in order to follow how relationships evolve along the story and the journeys.
- **Details**:
    - The "Relationships" view shows **one card per relationship state** (label, type from the configured list of state types, note); **transitions between states** connect the cards along each relationship's initial → … → final chain.
    - Each card displays its state's **anchor block** as a badge (whether the anchor is set or not); the agents participating in the state are viewed and edited via the state's **Edit** dialog.
    - Cross-navigation: from "Relationships", "View in Journeys view" switches to "Journeys" and focuses the state's anchor block (FN032; temporary visual state RG056).
    - **Derived journey membership**: a state is displayed iff its anchor block belongs to the journeys visible under the active journey filter (RG048); with "All journeys", all states are displayed.
    - **Agent filter (dual depending on the view)**: in "Relationships", it acts directly on the **agents associated with states** — it keeps only the state sequences containing at least one state associated with the filtered agent (transitions between kept states remain displayed); in "Journeys", it acts on agents' participations in blocks (unchanged).
    - The agent × agent matrix and the block sequence side panel are removed.
- **MVP scope**: the reworked "Relationships" view is part of the MVP.
