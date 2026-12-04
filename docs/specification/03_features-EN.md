# Hyperscript ::: Features

## Document Version
- **Version**: 1.0
- **Date**: 2026-11-09
- **Status**: initial.

---

## MVP scope reminder
- A project contains a single narrative map (the data model supports several maps).
- Only renaming the default map, editing its content and its reading export are functional.
- Toolbars are not implemented: the corresponding actions are exclusively accessible from the menu.
- The view scope is not decided beyond the minimum: "Journeys" view and "Preview" view.
- The application does not analyze journey consistency (post-MVP feature).
- The application exclusively targets Windows PCs.
- Zoom and editing functions (undo/redo) are to be defined during the design phase.
- The exact scope of the reading export will be specified later.
- No migration of existing planoscript projects.


---

# Application

## FN001: Launch the application
- **Description**: Launch the application.
- **References**: SU001 (home screen); home screen specified in `04_interface` (§9).
- **Expected behavior**:
    - At launch, the application displays a home screen allowing in particular to create a new project.
    - Only one instance of the application can run at a time: if an instance is already running, a new launch exits silently (single-instance guard).

## FN002: Quit the application
- **Description**: Quit the application.
- **References**: SU001 ; menu "Files › Quit" (Ctrl+Q).
- **Expected behavior**:
    - If the current project is modified, the application offers "Save", "Don't save", "Cancel" before quitting.
    - Cancelling keeps the project open and the application running.

## FN003: Display the change log
- **Description**: Display the change log of each application version.
- **References**: menu "About › Change Log".
- **Expected behavior**:
    - A dialog presents the list of versions and the associated changes.

## FN004: Display the "about" information
- **Description**: Display the application's "about" information message.
- **References**: menu "About › About Hyperscript".
- **Expected behavior**:
    - A dialog presents the general information about the application.


---

# Project

## FN005: Create a new project
- **Description**: Create a new narrative project.
- **References**: SU001 ; menu "Files › New Project..." (Ctrl+N) ; home screen.
- **Expected behavior**:
    - The project can be created from the menu, the keyboard shortcut or the home screen.
    - The new project is an unsaved project: it resides in memory and is not associated with any file until the user saves it.
    - It is named "New project" and contains a narrative map named "Main narrative map".
    - Only one project can be open at a time; creating a new project replaces the current one (with a save confirmation if modified).
    - The project has a stable identifier, a name, a creation date and a last modification date; the file path is an application state, not business data.

## FN006: Open a project
- **Description**: Open a project from the file system.
- **References**: SU001 ; menu "Files › Open..." (Ctrl+O).
- **Expected behavior**:
    - The user chooses a valid project file on the file system.
    - In case of an invalid, incompatible or unreadable file, the application shows a clear error message and keeps the current project unchanged.
    - If the current project is modified, a save confirmation is offered before opening.

## FN007: Open a recent project
- **Description**: Open a project from the recent projects list.
- **References**: SU001 ; menu "Files › Recent Projects".
- **Expected behavior**:
    - The menu presents a dynamic list of previously saved or opened projects.
    - The list respects the configured limit of recent projects.
    - Files that no longer exist are removed from the list.
    - The same handling of invalid files and save confirmations as FN006 applies.
- **MVP scope**:
    - "Files › Recent Projects" entry greyed out in the MVP (feature out of the MVP).

## FN008: Save the project
- **Description**: Save the project.
- **References**: SU001 ; menu "Files › Save" (Ctrl+S).
- **Expected behavior**:
    - If the project is already associated with a file, saving occurs without a new dialog.
    - If the project has never been saved, the application asks for a name and a location (behavior equivalent to FN009).
    - The action is disabled as long as the project is not modified.
    - Saving adds the project to the recent projects list.

## FN009: Save the project as...
- **Description**: Save the project under another name or in another location.
- **References**: SU001 ; menu "Files › Save as..." (Ctrl+Shift+S).
- **Expected behavior**:
    - The user chooses a name and a location.
    - The saved copy becomes the current project.
    - The action adds the project to the recent projects list.

## FN010: Close the project
- **Description**: Close the current project.
- **References**: SU001 ; menu "Files › Close" (Ctrl+W).
- **Expected behavior**:
    - If the project is modified, the application offers "Save", "Don't save", "Cancel".
    - After closing, no project is open (back to the home screen).

## FN011: Rename the project
- **Description**: Edit the label (name) of the current project.
- **References**: SU001. **Outside the menu**: no dedicated menu option.
- **Expected behavior**:
    - The project label is a business attribute editable via a project edit window (specification of this window to come).
    - Any label change updates the last modification date and marks the project as modified.
    - The label is not subject to uniqueness.


---

# Narrative map

## FN012: Rename the narrative map
- **Description**: Rename the project's narrative map.
- **References**: SU002 (MVP scope: only renaming the default map is available).
- **Expected behavior**:
    - Renaming is done by directly editing the label or via an edit dialog.
    - Any renaming marks the map, and therefore the project, as modified, and updates the last modification dates.

## FN013: Export the narrative map as a reading document
- **Description**: Export the current narrative map as a standalone reading document (HTML), viewable in a standard browser.
- **References**: SU002 (map exchange, post-MVP), SU007 ; menu "Files › Export Project..." (TSK42, session 12) ; "Files › Export Map..." stays greyed out.
- **Expected behavior**:
    - The export is launched from the "Files" menu (no toolbar in the MVP).
    - The export writes the files directly in the folder chosen by the user: `index.html` (links to every journey page and to the agents page) and all the pages needed for hypertext navigation: one page per journey (`journey-<id>.html`), an agents page (`agents.html`), and a shared stylesheet (`style.css`, referenced relatively) (TSK42, session 12; revised session 14 TSK39 5.3: no more sub-folder named after the project).
    - The document is standalone: no server, no Internet connection, no external dependency; it displays correctly in Chrome, Firefox and Edge.
    - The home page offers the choice of the reading mode; only the "by journey" mode is available in the MVP.
    - In "by journey" mode: an intermediate page lists the map's journeys; choosing a journey displays the complete linear sequence of its blocks.
    - Each block is rendered by its label (paragraph title) and its content (body text); if the content is empty, only the label is displayed. Transitions are rendered inline; **the participating agents under the content, line prefixed "Participations:"**; **relationship states anchored to this block listed under the block, each line prefixed "Relationships:"** (TSK39 4.1/4.2, labels TSK41): state type, label, participating agents, content (note as a tooltip on hover) — rendering of the **states anchored to the block**, with no dedicated relationship-history section (TSK54, session 14).
    - The reading order is the journey's reading sequence (computed from the Start block), independently of the graphical positions.
    - Each reading page offers a link back to the index.
    - The export marks neither the map nor the project as modified.
- **Note**: the export is done via the "Files › Export Project..." entry (TSK42, session 12); "Files › Export Map..." and "Files › Import Map..." stay greyed out until further notice (JSON map/agent exchange between projects = post-MVP).


---

# Narrative blocks

## FN014: Create a narrative block
- **Description**: Create a narrative block in the narrative map. The type — Start, Scene, Pivot, Condition or End — is chosen at creation and immutable afterwards.
- **References**: SU003 ; menu "Project › Blocks › New" (type choice).
- **Expected behavior**:
    - In the MVP, creation is done exclusively from the menu (no toolbar).
    - The block is created with an identifier unique within the map, the default label of its type, and the visual rendering corresponding to its type.
    - In the MVP (creation from the menu), it is positioned automatically at the first free spot in the **currently visible area** (follows the scrollbars), snapped to the alignment grid (always visible and active) - revised session 12 (TSK39 3.3); falls back to the first free spot to the right of the Start block (anchored on its current position, TSK16 option B) when the visible area is full. Creation from another view first switches to the "Journeys" view (TSK39 1.4).
    - It has two active attachment ports: incoming (left) and outgoing (right).
    - It is not resizable.
    - No orphan block: the newly created block is attached to the active journey if the journey filter is enabled, to the default journey otherwise.
    - The Start block is unique: it is created automatically when the narrative map is created and cannot be created manually or duplicated.
    - Any creation marks the map, and therefore the project, as modified.

## FN015: Edit a block's attributes
- **Description**: Edit the editable attributes of a block via an edit dialog.
- **References**: SU003 ; menu "Project › Blocks › Edit...".
- **Expected behavior**:
    - The edit dialog presents the editable attributes: label, note (annotation) and narrative content. The type is not editable.
    - The dialog also presents the "Agents" list of the project with the current participants checked - same principle as the journey attachments (TSK39 session 12, 3.1).
    - The structured condition fields (kind / Artefact reference / label, ex-FN035) were **removed from the model** session 12 (TSK39 3.2): a Condition block only carries label, note and content.
    - The label is not subject to uniqueness within the map.
    - Any attribute change marks the map, and therefore the project, as modified.

## FN016: Duplicate a block
- **Description**: Duplicate an existing block.
- **References**: SU003.
- **Expected behavior**:
    - The copy carries a distinct name ("{label} (copy)") and a new identifier.
    - The copy is attached to the active journey.
    - The Start block cannot be duplicated.
    - Any duplication marks the map, and therefore the project, as modified.

## FN017: Move a block
- **Description**: Position or reposition a block in the workspace (visualization).
- **References**: SU003, SU006.
- **Expected behavior**:
    - Moving is done by drag-and-drop with the mouse (PC), stylus or touch mode (tablet).
    - While moving, the block position is free; on release it snaps to the grid (RG046).
    - The position (x, y) is kept between sessions via the graphical metadata file associated with the project.
    - The block is not resizable.
    - Any move marks the map, and therefore the project, as modified.

## FN018: Delete a block
- **Description**: Delete a block from the narrative map.
- **References**: SU003 ; menu "Project › Blocks › Delete...".
- **Expected behavior**:
    - If data is associated with the block, a confirmation is requested.
    - Deletion cascades to its transitions, participations, anchored relationships and journey attachments.
    - Any deletion marks the map, and therefore the project, as modified.

## FN019: Manage a block's journey attachments
- **Description**: Edit the list of journeys a block is attached to.
- **References**: SU003, SU005.
- **Expected behavior**:
    - Attachments are managed via a multi-choice list of journeys, presented in the block's edit dialog, among the existing journeys of the map.
    - The list cannot be emptied: no orphan block (a block cannot be removed from its last journey).
    - The option is disabled if the map has a single journey.
    - Any attachment change marks the map, and therefore the project, as modified.


---

# Transitions

## FN020: Create a transition
- **Description**: Create a directed transition between two blocks of the narrative map.
- **References**: SU004 ; menu "Project › Transitions › New".
- **Expected behavior**:
    - In the MVP, creation is initiated from the menu (no toolbar).
    - The user selects a source block; if no block is active, it becomes active. A connection (temporary trace) then follows the cursor until the click on the target block's port.
    - The transition is directed: the source block's outgoing port is linked to the target block's incoming port.
    - Chaining is constrained by the block-type matrix: Start → Scene or Pivot; Scene → Scene, Pivot or End; Pivot → Condition; Condition → Scene or End; End → none. Cycles remain allowed (e.g. Scene → Pivot → Condition → the same Scene).
    - The application refuses creation if a transition already exists for the ordered pair of blocks (source, target), or if the chaining of the two block types is not allowed by the matrix.
    - The transition is represented by a line; it follows the moves of the blocks it links and is not movable as such.
    - Journey membership is derived: a transition belongs to a journey if and only if both its blocks belong to it (no direct attachment).
    - Any creation marks the map, and therefore the project, as modified.

## FN021: Annotate and edit a transition
- **Description**: Annotate a transition with free text and edit its editable attributes.
- **References**: SU004 ; menu "Project › Transitions › Edit...".
- **Expected behavior**:
    - Annotation is done via the transition's edit dialog ("Note" field).
    - The transition's note is shown in a tooltip on hover over the representative line.
    - A transition carries no condition (the structured condition was removed from the model, TSK39 session 12).
    - Any modification marks the map, and therefore the project, as modified.

## FN022: Delete a transition
- **Description**: Delete a transition between two blocks.
- **References**: SU004 ; menu "Project › Transitions › Delete...".
- **Expected behavior**:
    - A confirmation is requested before deletion.
    - Deleting a transition removes no journey attachment (membership is derived from the blocks, RG041); it is independent of block deletion (except for the FN018 cascade).
    - Any deletion marks the map, and therefore the project, as modified.


---

# Journeys

## FN023: Create a journey
- **Description**: Create a journey in the map.
- **References**: SU005 ; menu "Project › Journeys › New" ; journey list in "Display › Journey".
- **Expected behavior**:
    - Creation is done via an edit dialog opened by "Project › Journeys › New" (label and note entered, label proposed by default) - TSK39 session 12 (1.8).
    - The new journey receives a unique identifier, the entered label and the entered note.
    - The new journey is not activated: the active journey remains unchanged (if the journey filter is disabled, all journeys are active).
    - Any creation marks the map, and therefore the project, as modified.

## FN024: Rename and describe a journey
- **Description**: Edit the label and note of a journey.
- **References**: SU005.
- **Expected behavior**:
    - Editing is done via an edit dialog, preceded by a journey selection window (session 14, TSK39 5.2).
    - Any modification marks the map, and therefore the project, as modified.

## FN025: Duplicate a journey - **removed session 12 (TSK39 1.9)**
- **Description**: journey duplication was removed (menu entry "Project › Journeys › Copy", use case and rule RG043 deleted). The number is kept for traceability.

## FN026: Activate a journey
- **Description**: Activate a journey as the active journey.
- **References**: SU005 ; journey list in "Display › Journey".
- **Expected behavior**:
    - Activation is done from the journey list; in "Display > Journey", the default journey's entry carries the "(default)" suffix (session 14, TSK39 5.1).
    - Activation makes the journey the active one: the display filter applies to it (FN029) and new blocks are attached to it (FN014).
    - Re-checking "All journeys" resets the active journey to the default one, **without marking the map as modified** (non-persisted session state, RG047/RG039 revised; TSK53, session 14).
    - Activation marks the map, and therefore the project, as modified.

## FN027: Delete a journey
- **Description**: Delete a journey from the narrative map.
- **References**: SU005.
- **Expected behavior**:
    - Deleting the last journey of the map is impossible: the application shows an explanatory message.
    - Deletion is done via a journey selection dialog, then a confirmation - TSK39 session 12 (1.8).
    - **The block attachments of the deleted journey are reassigned to the default journey**.
    - If the deleted journey was the default one, the oldest remaining journey becomes the default; if it was the active one, the default journey becomes the active one.
    - Any deletion marks the map, and therefore the project, as modified.

## FN038: Set the default journey
- **Description**: Designate one of the map's journeys as the default journey.
- **References**: SU005 ; menu "Project › Journeys › Set as Default...".
- **Expected behavior**:
    - The designation is done via a dialog selecting the journey to set as default.
    - There is always only one default journey: the designation replaces the current default journey.
    - The default journey is the one to which new blocks are attached when the journey filter is disabled (otherwise, it is the active journey, FN014), and the one used for reassignment of attachments when a journey is deleted.
    - The designation does not change the active journey.
    - Any designation marks the map, and therefore the project, as modified.


## FN039: Filter the display by agent
- **Description**: Filter the display by agent — **dual depending on the view**: in the "Journeys" view, on participations (blocks the agent participates in); in the "Relationships" view and the "Preview" preview, directly on the agents associated with relationship states — in the views bearing on the narrative map, not in the "Agents" view.
- **References**: SU006, SU008 ; rules RG063 (agent filter), RG064 (intersection with the journey filter).
- **Expected behavior**:
    - Entry point: checkable "All agents" item at the top of "Display > Agent" (checked = filter disabled, default when a project is opened); checking an agent activates the agent filter.
    - With the agent filter active, the behavior is **dual depending on the view**: in the "Journeys" view, only the blocks the agent participates in, the transitions whose two blocks are visible and the participations whose block is visible remain fully visible; in the "Relationships" view (and the "Preview" preview), the filter acts directly on the **agents associated with relationship states** — only the **relationship states the agent participates in** (among the state's participating agents) and the transitions between kept states remain fully visible; in all cases, other elements are dimmed (reduced opacity) and non-interactive.
    - Agent filter and journey filter active at the same time: intersection of the two filters (RG064).
    - The agent filter is not persisted between sessions and does not mark the map as modified.

---

# Visualization

## FN028: Navigate in the workspace
- **Description**: Navigate in the graphical workspace of the narrative map.
- **References**: SU006.
- **Expected behavior**:
    - Navigation is done with the horizontal and vertical scroll bars.
    - The workspace (visualization) is virtually unlimited (within operating system limits).
    - The block alignment grid is always visible and active.
    - Scroll bar positions and zoom level are not business data: they are not kept between sessions and do not mark the map as modified.
    - The window starts at 1280×720 (`window_width`/`window_height`, initial geometry `setGeometry(100, 100, ...)` like planoscript) and is **freely resizable down** - no fixed minimum size (TSK34, session 10); the effective minimum is driven by the views (e.g. `setMinimumSize(0, 0)` on the matrix view, TSK30); the interface remains fully functional at 1280×720.
    - Zoom is to be defined during the design phase.

## FN029: Filter the display by journey
- **Description**: Display either all blocks, transitions and relationship states of the map, or only those of the active journey — in the views bearing on the narrative map ("Journeys", "Relationships" views, "Preview" preview), not in the "Agents" view.
- **References**: SU006.
- **Expected behavior**:
    - The filter switches between "show all" and "active journey".
    - Entry point: checkable "All journeys" item at the top of "Display › Journey" (checked = filter disabled); checking a journey activates that journey and the filter.
    - **The filter is disabled by default when a project is opened** and its state is not persisted between sessions.
    - **The filter applies to the views bearing on the narrative map** ("Journeys" view, "Relationships" view, "Preview" preview — **not to the "Agents" view**, agents being project-level): only the blocks of the active journey, the transitions whose two blocks belong to it, the participations whose block belongs to it, the **relationship states whose anchor block belongs to it** and the **transitions between states whose two states' anchor blocks belong to it** remain fully visible; other elements are dimmed (reduced opacity) and non-interactive while the filter is active.
    - Switching from one journey to another instantly updates the display of the views concerned.
    - Filtering does not mark the map as modified.


---

# Agents and participations

## FN030: Associate agents with a block
- **Description**: Associate or dissociate one or more agents with a block of the narrative map.
- **References**: SU008 ; block context menu "Add Participation" ("Journeys" view) ; menu "Project > Agents > Add Participation" (normalized label session 12, TSK39 1.3) ; "Agents" list of the block edit dialog (FN015).
- **Expected behavior**:
    - From the "Journeys" view, a block's context menu ("Add Participation") opens a dialog listing all the project's agents with their current participation status for this block (checked/unchecked). Checking associates, unchecking dissociates. Same from the "Agents" list of the block edit dialog (FN015, TSK39 session 12 3.1).
    - The entry is greyed out unless the "Journeys" view is active with a block selected (TSK39 session 12 1.3).
    - The dialog allows creating a new agent and associating it in a single operation (rules of FN031).
    - The application prevents a duplicate participation (agent, block).
    - The participating agents of a block are represented by badges on the block in the "Journeys" view.
    - Journey membership is derived: a participation belongs to a journey if and only if its block belongs to it.
    - Any association or dissociation marks the map, and therefore the project, as modified.

## FN031: Manage the project's agents
- **Description**: Create, rename, edit or delete an agent of the project.
- **References**: SU008, SU009 ; submenu "Project › Agents" (New.../Edit.../Delete...) ; "Journeys" and "Agents" views.
- **Expected behavior**:
    - An agent belongs to the project; it is characterized by an identifier unique within the project, a label, a type (Character or Artefact), a note and a narrative content.
    - Deleting an agent cascades to all its participations and all its relationships, with a prior confirmation indicating the number of deleted elements.
    - Any creation, modification or deletion of an agent marks the project as modified.

## FN032: Cross-view navigation
- **Description**: Switch from one view to another while targeting an entity, in order to examine its relationships in the other representation.
- **References**: SU009, SU012.
- **Expected behavior**:
    - From the "Journeys" view, "View in Agents view" switches to the "Agents" view and highlights the targeted block's column.
    - From the "Agents" view, "View in Journeys view" switches to the "Journeys" view and sets the focus on the block (or on all the blocks of an agent).
    - From the "Relationships" view, "View in Journeys view" switches to the "Journeys" view and sets the focus on the **anchor block of the targeted relationship state**.
    - From the "Journeys" view, switching to the "Relationships" view **highlights the relationship states anchored to the block** currently selected in "Journeys", if this block belongs to the active filter (TSK54, session 14).
    - The focus is a temporary visual state: a click in the empty area or the Escape key releases it.
    - Navigation marks neither the map nor the project as modified.

## FN033: Reading preview (the "Preview" view)
- **Description**: Display in the "Preview" view a read-only reading preview of the current narrative map.
- **References**: SU010, SU007 (reading HTML export via "Files › Export Project...", TSK42 session 12) ; "Preview" tab of the tab bar ; Journey/Agent filters (FN029, FN039, RG048/RG063/RG064) ; design `docs/conception/05_preview-EN.md` (TSK37).
- **Expected behavior**:
    - The "Preview" tab is present in the tab bar next to the "Agents", "Journeys" and "Relationships" views; menu entry "View > Preview" active (switches to the view, TSK39 session 12 1.1; renamed from "Export", TSK37).
    - The view hosts the filter side panel (same `FiltersSidePanel` as the "Journeys" view, without the block list), mirrors of the "Display" menu and of the other views.
    - The preview is read-only: no interaction on the content; internal hypertext links are anchors with passive scroll only.
    - The preview is regenerated on each switch to the "Preview" tab, **and** after each model change when the view is already active; never in the background.
    - Rendering is dynamic according to the active filters (RG048/RG063/RG064): active journey filter → active journey only ("All journeys" → all journeys); agent filter → the blocks the agent participates in, transitions whose both blocks are visible, **relationship states the agent participates in** (among the state's participating agents); elements outside the filters are **omitted from the rendering**.
    - Rendered sections: a) project (`lb`); b) agent list `lb (typ)` (links to g); c) map (`lb`); d) journey list (links to e); e) journey: sequence of blocks from Start in reading-sequence order (RG044), each block with `lb`, `typ`, `content` (note as a tooltip on hover), **the participating agents under the content, line prefixed "Participations:"** (TSK39 4.1, label TSK41 session 12), transitions rendered inline, then **the relationship states anchored to this block, each line prefixed "Relationships:"** (state type, label, participating agents, `content`, note as a tooltip on hover — TSK39 4.2, label TSK41 session 12) — rendering of the **states anchored to the block**, with no separate final section (TSK54, session 14); branches not connected to Start are rendered marked after the flow; f) orphans: blocks with no incoming nor outgoing transition; g) project agents `lb (typ)` (TSK39 4.4), `content`, note as a tooltip. No condition fields anymore (removed from the model, TSK39 3.2/4.3). Label as title, content as body text (label only if empty).
    - Viewing the preview and applying filters mark neither the map nor the project as modified.
- **Note**: view renamed "Preview" (TSK37, session 11); the reading export is done via "Files > Export Project..." (FN013/SU007, TSK42 session 12); "Export Map..." stays greyed out (exchange between projects, post-MVP) — the coexistence "Preview" (in-app view) / "Export Project..." (file) is assumed.


---

# Relationships between agents

## FN034: Manage a relationship state
- **Description**: Create, annotate, edit or delete a **relationship state** — defined by a label, a state type, a note, content, an anchor block and the participating agents.
- **References**: SU011 ; menu "Project › Relations".
- **Expected behavior**:
    - The state type is chosen from the state type list of the configuration file (FN037).
    - The state is **mandatorily anchored to a single narrative block**; depending on the state type (business rules): the initial state is anchored to the map's Start block, the final state to the End block of the relevant journey; anchoring of the other state types will be specified later.
    - The **agents participating in the state** are chosen at creation and editable on update (several agents possible); the same agent appears only once per state.
    - In the creation/edit dialog, the anchor block list is ordered by minimum rank across all journeys (ties by block identifier) — same rule as the block list of the "Journeys" view side panel.
    - Journey membership is **derived from the anchor block**: a state belongs to a journey iff its anchor block does.
    - The note is shown in a tooltip on hover.
    - Deleting an agent deletes its participations in relationship states; deleting a block cascades to the states anchored to it (and their transitions).
    - Any creation, modification or deletion marks the map, and therefore the project, as modified.


---

# Conditions

## FN035: Manage a Condition block's condition - **removed session 12 (TSK39 3.2)**
- **Description**: the structured condition was **removed from the model** to simplify it (kind / Artefact reference / label fields deleted from the edit dialog, the model and the preview). The number is kept for traceability. The block-type matrix (Pivot/Condition/End, RG028/RG030/RG031) is unchanged.


---

# "Relationships" view

## FN036: "Relationships" view
- **Description**: View the narrative map's relationship states in the "Relationships" workspace as **cards connected by transitions** — same appearance and mechanisms as the "Journeys" view (blocks connected by transitions) — each card displaying its **anchor block** as a badge, with cross-navigation to that block in the "Journeys" view (FN032).
- **References**: SU012 ; journey filter FN029 ; agent filter FN039 (dual depending on the view).
- **Expected behavior**:
    - One **card per relationship state**: label, type (read from the configured list of state types), note; **transitions between states** connect the cards along each relationship's initial → … → final chain.
    - Each card's **badge** is the state's **anchor block** (whether the anchor is set or not); the **agents participating in the state** are viewed and edited via the state's **Edit** dialog, not shown as badges.
    - **Derived journey membership**: a state is displayed iff its anchor block belongs to the journeys visible under the active journey filter (RG048); with "All journeys", all states are displayed. Active journey filter: states whose anchor block is outside the filter are dimmed (configured opacity) and non-interactive.
    - **Agent filter, dual**: in this view it acts directly on the **agents associated with states** — only state sequences containing at least one state associated with the filtered agent remain fully displayed (transitions between kept states stay visible), other states are dimmed and non-interactive; in the "Journeys" view it acts on agents' participations in blocks (unchanged).
    - Cross-navigation: "View in Journeys view" switches to "Journeys" and focuses the selected state's anchor block (FN032; temporary visual state RG056).
    - The reworked "Relationships" view is part of the MVP scope.


---

# Configuration

## FN037: List of relationship state types
- **Description**: Read the type of relationship states from a value list defined in a configuration file.
- **References**: SU011.
- **Expected behavior**:
    - In the MVP, the state types offered when creating a state (FN034) are read from the configuration file: initial, evolution, pivot, condition, final.
    - Enriching this list by the author is a post-MVP feature.

## FN040: Manage a transition between relationship states
- **Description**: Create, annotate, edit or delete a **directed transition between two relationship states** (source state → target state).
- **References**: SU013 ; menu "Project › Relations" ; "Relationships" view (FN036).
- **Expected behavior**:
    - In the MVP, creation is initiated from the menu or the context menu of the "Relationships" view (no toolbar): choice of source and target states, entry of a note.
    - The transition is directed: it links the source state to the target state; it is drawn as a line that follows the connected cards and is not movable as such.
    - **Branching is allowed at pivot/condition states** (several outgoing transitions); however, the **state sequence of a given journey is linear and cycle-free**: the application refuses to create a transition that would create a cycle in a journey's sequence.
    - The application refuses creation if a transition already exists for the ordered pair (source state, target state).
    - Journey membership is **derived**: a transition between states belongs to a journey iff the anchor blocks of both states belong to it.
    - The note is shown in a tooltip on hover over the line.
    - Deleting a state cascades to its transitions.
    - Any creation, modification or deletion marks the map, and therefore the project, as modified.


---

# Out of MVP scope / to be defined during the design phase

- Multi-map operations: creating, duplicating, deleting and navigating between several narrative maps of the same project (MVP: a single map per project; the model supports several maps).
- Importing a narrative map from a standalone file; no migration of existing planoscript projects.
- Technical map export intended for reimport; "by events" reading export — to be defined during the design phase.
- Workspace zoom; editing functions (undo/redo, history, cut/copy/paste) — to be defined during the design phase.
- Toolbars and sidebars — menu actions only in the MVP; sidebars to be defined during the design phase.
- Journey consistency check (dead ends, unfinished branches, single-branch Pivot, unreachable End) — post-MVP feature.
- Author enrichment of the relationship type list (FN037) — post-MVP.
- Relationships involving more than two agents — post-MVP.
- Finalization of the scenarios and features of the "Agents" and "Relationships" views and of the "Preview" preview — after the design phase.
