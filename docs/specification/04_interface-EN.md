# Hyperscript ::: User Interface Specification

## Document Version
- **Version**: 1.0
- **Date**: 2026-11-09
- **Status**: initial. The application is unilingual for now (English).


---

## General interface architecture

### Layout
- **Type**: main vertical layout (QVBoxLayout):
  - **Top**: menu bar (QMenuBar).
  - **Center**: tab bar, then the workspace (stacked pages: welcome message / project views).
  - **Bottom**: information bar, full width, 30 px.
- **Sidebars**: not planned in the MVP — to be defined during the design phase. *To be validated.*
- **Zoom bar**: none in the MVP (zoom post-MVP; "Display › Zoom" entries greyed out).

### Theme and style
- **Dark theme kept** (plano's charter 98): all colors, dimensions and fonts are read from `config.json` via a centralized theme module — **no hard-coded value in the UI code**.
- Palette (config.json defaults):
  - backgrounds: `bg_primary` `#1E1E1E`, `bg_surface` `#2D2D2D`; borders `border_color` `#383838`;
  - texts: `text_primary` `#FFFFFF`, `text_secondary` `#CCCCCC`; menu hover `menu_hover_bg` `#383838`;
  - connections: `connection_color` `#CCCCCC`, hover `connection_hover_color` `#E5C07B` (fixed sand); badges: `badge_bg_color` `#E5C07B`, `badge_border_color` `#F0F0F0`, `badge_text_color` `#1E1E1E`; error `error_color` `#D19A66`.
  - accents (welcome-page link, scroll bar hover, active tab underline): `block_scene_color` `#E5C07B` (sand);
- Font: Segoe UI; sizes in config (`menu_font_size_px` 12, `node_font_size_px` 13, `node_label_font_size_px` 9, `node_title_font_size_px` 14).
- Node (block): 80×40 px (`node_default_width`/`node_default_height`), corner radius 6 px.
- Grid: minor 20 px / major 80 px (`grid_minor_size`/`grid_major_size`), colors `#333333`/`#4A4A4A`, always visible, redrawn on the visible area only.
- "Agents" view: dots instead of a grid, purely decorative — spacing `agents_view_dot_spacing_px`, radius `agents_view_dot_radius_px`, color `agents_view_dot_color`; **invisible cell grid** for card positioning on drag release (`agents_view_cell_width`×`agents_view_cell_height`, anchored on the scene origin); agent cards `agents_view_card_width`×`agents_view_card_height` (larger than the 80×40 blocks, no ports) — adopted session 04 (TSK19b), invisible cell grid session 05 (TSK21).
- **Colors per narrative block type** (node border color): Start `#D19A66` (gold), Scene `#E5C07B` (sand), Pivot `#E06666` (red), Condition `#E06666` (red), End `#E5C07B` (sand) — adopted session 04 from the TSC visual test feedback (TSK16); Pivot and Condition deliberately share the same red, the type displayed inside the node tells them apart.
- "Relationships" view: right side panel width `relationships_view_panel_width_px`; color per **relationship state type** `state_type_colors` (indexed on the `state_types` configuration list); "all" labels of the two panel filter zones = `journey_list_all_label` / `agent_list_all_label`.


---

## Interface components

### 1. Application window menu bar
- **Type**: native QMenuBar, at the top of the window, dark theme.
- **Content and shortcuts**: specified in `docs/specification/05_menu-EN.yaml` (French version: `05_menu-FR.yaml`). Non-implemented entries remain stubs (greyed out).
- **Behavior**: menus are disabled when no project is open (except "About"); "Save" is disabled if the project is unmodified.

### 2. Window title bar
- Native OS title bar.
- Dynamic format: `Hyperscript : {project_label} ({file_path})` if the project is saved, `Hyperscript : {project_label}` otherwise; welcome message ("start your new project") when no project is open. *Application language to be confirmed (unilingual for now).*
- **Dimensions**: initial geometry `setGeometry(100, 100, 1280, 720)` (`window_width`/`window_height`, planoscript pattern); **no fixed minimum size** - the window is freely resizable down (TSK34, session 10), the effective minimum being driven by the views.

### 3. Tab bar (center)
- Height 40 px, dark theme. Named tabs, without numbering:
  - **Agents** — dedicated agents workspace, anchor dots + cards (see section 5, re-designed session 04), **default active** (display order swapped session 09 TSK28: Agents before Journeys; the default active tab changed to "Agents" session 10, TSK30);
  - **Journeys** — main view, graph of blocks and transitions;
  - **Relationships** — graph view of relationship states and their transitions (see section 6);
  - **Preview** — in-app reading preview (see section 7; renamed from "Export", TSK37 session 11).
- The bar is visible only when a project is open. Views are activated via the tab bar; the "Project › View" menu entries also switch to the target view (tab + page) - TSK39 session 12 (1.1).
- **MVP scope**: at minimum the "Journeys" and "Preview" tabs; "Agents" and "Relationships" according to the view scope to be decided. *To be validated.*
- Tab style: dark theme hover, selected tab bold with a visible 2 px bottom border in `block_scene_color` (sand `#E5C07B`).

### 4. Workspace — "Journeys" view
- **Type**: QGraphicsView. Graph of narrative blocks and their transitions.
- **Right side panel** (TSK33, session 10): same shared widget as the "Relationships" view (`FiltersSidePanel`, width `side_panel_width_px`) - **Journey Filter** and **Agent Filter** filter zones (renamed TSK40, session 12), mirrors of the "Display" menu (choosing a journey in the panel **activates** it FN026 and enables the filter FN029, like "Display > Journey", TSK30 4.1); the area below the filters stays empty in all views bearing on the narrative map. The panels of both views stay in sync with each other and with the Display menu on every filter change and every journey/agent CRUD. **Resizable and collapsible** (TSK35, session 10, revised session 11): dragging the handle resizes with a **hard floor** `side_panel_min_width_px` (the panel never reaches 0 by dragging), clicking the handle's chevron collapses/expands **keeping the handle visible** (otherwise Qt hides it too and the panel is lost for the session); the current width is shared between both views during the session but **not persisted**: every project creation/open restarts at the standard width `side_panel_width_px`; the collapsed state is session-only (RG047).
- **Grid**: always visible (20/80 px); blocks snap to the grid at creation and on release of a move (free position while dragging, TSK24).
- **Default position at map creation**: the Start block is placed at the left edge of the scene plus one major grid step (80 px), centered vertically within a major grid step (adopted session 04, TSK16); without a saved layout, the other blocks are placed in a column below the Start block. **User-created block** (menu or context menu): at the first free spot in the **currently visible area** (row-by-row scan from the top-left corner of the visible area, RG050), snapped to the grid (RG046) - revised session 12 (TSK39 3.3); falls back to the first free spot to the right of the Start block (TSK16 option B) when the visible area is full.
- **Scrolling**: horizontal and vertical scroll bars always visible; handle hover/active in `block_scene_color` (sand); auto-scroll when the mouse is within 50 px of an edge; initial scene 4000×4000 px, dynamically extended when blocks exceed it.
- **Selection and editing**: single selection (no multi-selection); selection outline as dashes in the block's type color (`node_selection_dash_pattern`, e.g. `[4.0, 4.0]` — shorter dashes, adopted session 04, TSK16); blocks moved by drag-and-drop; graphical elements hit-tested through an enlarged area (`shape()`); immediate tooltips on hover (block label + note, transition note).
- **Narrative block**: 80×40 px rectangle; border colored by type (color code above); active incoming (left) and outgoing (right) ports (8 px), **except the Start block (no incoming port) and End blocks (no outgoing port), whose port is hidden** (adopted 2026-11-11, TSK14; the business constraint is already covered by RG025/RG028); **type displayed** in the node, **label and note in a tooltip on hover**; badge with the participation count (agents present in the block): bottom-right corner of the node (2/3 of the badge inside the outline, 1/3 outside), 16 px diameter (`journeys_view_badge_diameter_px`), fixed `badge_bg_color` fill, `badge_border_color` outline, `badge_text_color` text; hidden at 0 participation, "9+" beyond 9; "Agents: …" line added to the tooltip.
- **Transition**: directed arrow, 2 px (`connection_color`), follows the connected blocks, not movable as such; hover as a solid line in `connection_hover_color` (fixed sand, adopted session 04, TSK16); note shown in a tooltip on hover; created with a temporary trace from the source block's outgoing port to the target block's incoming port; creation must start on the source's outgoing port and end on the target's incoming port (a click near the edge of a block lacking the required port counts as off-port, TSK14).
- **Journey filter**: applies to the **views bearing on the narrative map** (not to the "Agents" view); disabled by default when a project is opened; not persisted between sessions. With the filter active, only the blocks of the active journey, the transitions whose two blocks belong to it, and the participations whose block belongs to it, the **relationship states whose anchor block belongs to it** and the **transitions between states whose two states' anchor blocks belong to it** remain at full opacity; other elements are dimmed (opacity 0.25) and non-interactive.
- **Agent filter** (FN039/RG063, **dual depending on the view**): "Display > Agent" (checkable list, "All agents" on top, checked = filter disabled by default when a project is opened); in the "Journeys" view, filters on the blocks the agent participates in (transitions whose two blocks are visible, participations whose block is visible); in the "Relationships" view, directly on the **agents associated with relationship states** (states the agent participates in, transitions between kept states); with the journey filter active, **intersection** (RG064); not persisted; does not apply to the "Agents" view (RG048).
- **Context menus**: **dynamically aligned** with the application menu (same actions and handlers) according to the active view and the selected graphical objects; right-click selects the item under the cursor before opening the menu, so actions apply to the clicked item; on the empty grid, the creation entries carry the labels "New Block" (type submenu) and "New Transition" (adopted session 04, TSK16).

### 5. "Agents" view — re-designed session 04 (SU009, TSK19b)
- Workspace dedicated to agents (project level), distinct from the block graph: `bg_primary` background **identical to the "Journeys" view**, but dressed with **anchor dots instead of a grid** (spacing/radius/color in config, drawn on the visible area only) (RG065).
- Each project agent is represented by a **card** (`agents_view_card_width`×`agents_view_card_height`, larger than the 80×40 blocks, **no ports**) displaying label and type; card outline in `block_scene_color` (sand, TSC feedback session 04); note in a tooltip on hover (RG054); **no participation-count badge** on the card — participations and relationships are handled in other views (RG066).
- Cards are freely movable **in 2D** during a move (no corridor, no snap while dragging); **on release**, the card snaps to the nearest cell of the invisible cell grid (`agents_view_cell_width`×`agents_view_cell_height`, anchored on the scene origin; nearest free cell if the target cell is occupied); the release cell must lie within the bounding box of the other cards expanded by one cell (otherwise nearest free cell in that region; single card = free) (RG065, TSK23). On agent **creation**, the card is placed on the **first free cell scanned row by row from the top-left corner** of the invisible grid, **offset by a margin equal to the gap between two cards** (cell − card = 40 px on both axes, computed from config — session 10 TSK30, margin added TSK31, replaces TSK22); the workspace is **extensible rightwards/downwards only** (the scene is anchored on (0, 0), its left/top edges never go below 0 — same constraint for card moves, bounded by the scene). Single selection (RG049); hit-testing through an enlarged `shape()` (RG053); immediate tooltips (RG054).
- Context menu aligned with the application menu (RG055): Edit.../Copy/Delete.../Add Participation for an agent card.
- The filters (journey, agent) do not apply to this view (RG048/RG063).
- Card positions are persisted **at project level** in the graphics metadata (project layout file, distinct from the per-map layouts — structure matching the business model: agents belong to the project, RG067), restored on reopening; no business value.

### 6. "Relationships" view (SU012 / FN036)
- **Type**: graphical workspace (QGraphicsView) displaying **relationship states** as **cards connected by state transitions** — same appearance and mechanisms as the "Journeys" view (blocks connected by transitions) — with a **right side panel** (shared `FiltersSidePanel` widget, width `side_panel_width_px`, RG059) containing the two filter zones "Journey Filter" and "Agent Filter", mirrors of the "Display" menu.
- **State card**: same dimensions as a block (80x40 `node_default_width/height`), border colored by **state type** (`state_type_colors`, indexed on `state_types`), label and type displayed, note in a tooltip on hover (RG054); **badge = the state's anchor block** (same badge style as the "Journeys" view, bottom-right corner); the agents participating in the state are not badges — they are viewed and edited via the state's Edit dialog.
- **State transition**: directed arrow between two state cards (same rendering rules as block transitions: 2 px `connection_color`, follows the cards' moves, not movable as such, note in a tooltip on hover).
- **Grid, scrolling, positioning**: identical to the "Journeys" view (20/80 px grid always visible, snap to grid on drag release, horizontal and vertical scrollbars always visible, initial scene 4000x4000 px extending rightwards/downwards only, a new card is created at the first free spot of the current visible area).
- **Filters applied to the view**: journey filter (RG048) — states whose anchor block is outside the filter are dimmed (configured opacity) and non-interactive, as are state transitions whose two anchor blocks are outside the filter; agent filter (RG063, dual) — acts directly on the agents associated with relationship states: only the states the agent participates in and the transitions between kept states remain fully visible, other states are dimmed and non-interactive.
- **Selection and menus**: single selection (RG049); right-click on a state card -> context menu aligned with the application menu (`Project › Relationships`: New.../Edit.../Delete... of a state, Transitions submenu for state transitions, RG055) + "View in Journeys view" (FN032: switches to "Journeys" with the focus on the state's anchor block, temporary visual state RG056); right-click on the empty grid -> creation entries ("New State", "New Transition" submenu).
- **MVP scope**: the "Relationships" view as defined here is part of the MVP.
### 7. "Preview" view (in-app reading preview)
- "Preview" workspace (renamed from "Export", TSK37 session 11): read-only reading preview of the current narrative map — internal hypertext links are anchors with passive scroll only, no interaction on the content.
- Regenerated on each switch to the "Preview" tab, **and** after each model change when the view is already active; never in the background.
- The view hosts the **filter side panel** (same `FiltersSidePanel` widget as the "Journeys" view, without the block list), mirrors of the "Display" menu and of the other views.
- Rendering is **dynamic according to the active filters** (Journey and/or Agent — RG048/RG063/RG064; RG047 unchanged: disabled on open, session-only, not persisted, marks nothing modified): active journey filter → active journey only ("All journeys" → all journeys); agent filter → the blocks the agent participates in, transitions whose both blocks are visible, **relationship states the agent participates in**; elements outside the filters are **omitted from the rendering**.
- Rendered sections (internal anchors b→g, d→e): a) project (`lb`); b) agent list `lb (typ)` (links to g); c) map (`lb`); d) journey list (links to e); e) journey: sequence of blocks from Start in reading-sequence order (RG044), each block with `lb`, `typ`, `content` (note in a tooltip on hover), **the participating agents under the content, line prefixed "Participations:"** (TSK39 4.1, label TSK41 session 12), transitions rendered inline, then **the relationship states anchored to this block, each line prefixed "Relationships:"** (state type, label, participating agents, `content`, note in a tooltip) — rendering of the **states anchored to the block**, with no separate final section; branches not connected to Start are rendered marked after the flow; f) orphans: blocks with no incoming nor outgoing transition; g) project agents `lb (typ)` (TSK39 4.4), `content`, note in a tooltip; no condition fields anymore (removed from the model, TSK39 3.2/4.3). Label as title, content as body text (label only if empty).
- Part of the **minimal MVP**. Design: `docs/conception/05_preview-EN.md` (TSK37, session 11).
- Viewing the preview and applying filters mark neither the map nor the project as modified.

### 8. Information bar (bottom)
- Full width, height 30 px, dark theme (surface background, top border).
- Displays a contextual message depending on the selected object (block, transition, participation, relationship, agent); empty when nothing is selected. Information bar messages do not mark the project as modified.

### 9. Welcome message
- Displayed in the center as long as no project is open (the tab bar is hidden).
- Centered text, 40 px padding, dark theme: title + paragraph with a "create a new project" link in `block_scene_color` (sand) triggering project creation.


---

## Zoom
- Out of the MVP: the "Display › Zoom" entries (in/out/reset, Ctrl+= / Ctrl+- / Ctrl+0) remain greyed out; no zoom bar. Zoom will be added after the MVP (to be defined during the design phase).


---

## Open points to be validated during the design phase
1. Shapes/icons of the 5 narrative block types and of transitions — color code adopted session 04 from the visual test feedback (TSK16, see "Theme and style").
2. Badges: participation count in the "Journeys" view — adopted session 03 (see section 4); incoming/outgoing transition counts in the "Agents" view (to be re-designed).
3. Mockup of the "Relationships" view (see section 6).
4. Content of the "Agents" view (re-design).
5. Sidebars (whether to integrate them or not).
6. Zoom (post-MVP).
7. MVP scope of the views beyond the minimum "Journeys" + "Preview".
