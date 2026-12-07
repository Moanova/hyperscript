# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : test_preview_service.py
# Version      : 1
# Date         : 2026-11-23
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
"""Unit tests for PreviewService (TSK38) - the reading preview HTML of a
narrative map (SU010/FN033, conception docs/conception/05_preview-FR/EN.md).

Covered: sections a)-g) in order, RG044 reading order of the journey flow,
transitions inline, relationships anchored under their block (point e),
orphan blocks (no incoming nor outgoing transition), unreachable branches
marked, journey filter, agent filter (RG063/RG064 intersection), HTML
escaping, note anchors, and the read-only guarantee (never marks modified).
"""

from core.models.data_model import Block, Journey, Participation
from core.services.project_service import ProjectService
from core.services.journey_service import JourneyService
from core.services.transition_service import TransitionService
from core.services.journey_sequence_service import JourneySequenceService
from core.services.preview_service import PreviewService
from usecases.project_management import CreateProjectUseCase
from usecases.agent_management.create_agent_usecase import CreateAgentUseCase
from usecases.relationship_management.create_relationship_state_usecase import CreateRelationshipStateUseCase


def make_project():
    service = ProjectService()
    project = CreateProjectUseCase(service).execute()
    return service, project, project.narrative_maps[0]


def add_block(nm, typ, lb=None, journey_id=None, note=None, content=None):
    # TSK39 (3.2/4.3): the structured condition was removed from the model
    block = Block(id=nm.get_next_id('block'), lb=lb or typ, typ=typ,
                  note=note, content=content)
    nm.block.append(block)
    JourneyService.attach_block(nm, block.id, journey_id or nm.journey[0].id)
    return block


def start_block(nm):
    return next(b for b in nm.block if b.typ == "Start")


def test_sections_a_to_g_in_order():
    service, project, nm = make_project()
    a = CreateAgentUseCase(service).execute(lb="Alice")
    j = nm.journey[0]
    html = PreviewService.build_preview_html(project, nm)
    i_h1 = html.index(f"<h1>{project.lb}</h1>")                       # a) project
    i_agents_list = html.index("<h2>Agents</h2>")                      # b) agent list
    i_map = html.index(f"<h2>{nm.lb}</h2>")                             # c) map label
    i_journeys = html.index("<h2>Journeys</h2>")                       # d) journey list
    i_journey_sec = html.index(f'<h2 id="journey-{j.id}">')            # e) journey flow
    i_orphans = html.index("<h2>Orphan blocks</h2>")                   # f) orphans
    i_agents_sec = html.index('<h2 id="agents">')                      # g) agents detail
    assert i_h1 < i_agents_list < i_map < i_journeys < i_journey_sec < i_orphans < i_agents_sec
    # b) links to g), d) links to e) - TSK39 (4.4): agent "label (type)"
    assert f'<a href="#agent-{a.id}">Alice (Character)</a>' in html
    assert f'<a href="#journey-{j.id}">' in html
    # g) agent detail with anchor, "label (type)"
    assert f'<h3 id="agent-{a.id}">Alice (Character)</h3>' in html


def test_flow_follows_rg044_order_and_renders_block_fields():
    service, project, nm = make_project()
    start = start_block(nm)
    s1 = add_block(nm, "Scene", "S1", content="line1\nline2")
    s2 = add_block(nm, "Scene", "S2")
    p = add_block(nm, "Pivot", "P1")
    TransitionService.create_transition(nm, start.id, s1.id)   # t1
    TransitionService.create_transition(nm, start.id, p.id)     # t2
    TransitionService.create_transition(nm, s1.id, s2.id)       # t3
    JourneySequenceService.recompute_all(nm)  # RG044 ranks
    html = PreviewService.build_preview_html(project, nm)
    # RG044 order: Start, S1, S2, P1 (branch of S1 explored before P1)
    i_start = html.index(f'id="block-{start.id}"')
    i_s1 = html.index(f'id="block-{s1.id}"')
    i_s2 = html.index(f'id="block-{s2.id}"')
    i_p = html.index(f'id="block-{p.id}"')
    assert i_start < i_s1 < i_s2 < i_p
    # label + type, content with preserved line break
    assert "S1 (Scene)" in html[i_s1:i_s2]
    assert "line1<br>line2" in html[i_s1:i_s2]


def test_transition_rendered_inline_with_note_anchor():
    service, project, nm = make_project()
    start = start_block(nm)
    s1 = add_block(nm, "Scene", "S1")
    t = TransitionService.create_transition(nm, start.id, s1.id, note="go on")
    html = PreviewService.build_preview_html(project, nm)
    i_start = html.index(f'id="block-{start.id}"')
    i_s1 = html.index(f'id="block-{s1.id}"')
    seg = html[i_start:i_s1]
    assert "&rarr;" in seg and "S1" in seg
    assert f'#note-transition-{t.id}' in seg


def test_condition_block_renders_without_condition_fields():
    # TSK39 (4.3): a Condition block renders label (type) + content only - no
    # condition kind/ref/label anymore (removed from the model, 3.2)
    service, project, nm = make_project()
    add_block(nm, "Condition", "C1", content="branch body")
    html = PreviewService.build_preview_html(project, nm)
    assert "C1 (Condition)" in html
    assert "branch body" in html
    assert "kind=" not in html and "ref_agent_id" not in html


def test_participating_agents_rendered_under_block_content():
    # TSK39 (4.1): the agents participating in a block are listed under its
    # content, above the anchored relationship states (FN033 revised)
    service, project, nm = make_project()
    alice = CreateAgentUseCase(service).execute(lb="Alice", typ="Character")
    bob = CreateAgentUseCase(service).execute(lb="Bob", typ="Artefact")
    s1 = add_block(nm, "Scene", "S1", content="scene text")
    nm.participation.append(Participation(id=nm.get_next_id('participation'), agent_id=alice.id, block_id=s1.id))
    nm.participation.append(Participation(id=nm.get_next_id('participation'), agent_id=bob.id, block_id=s1.id))
    st = CreateRelationshipStateUseCase(service).execute(
        "knows", "evolution", s1.id, [alice.id, bob.id])
    assert st is not None
    html = PreviewService.build_preview_html(project, nm)
    i_content = html.index("scene text")
    i_agents = html.index("Participations: Alice, Bob")  # TSK41: label "Participations:"
    i_rel = html.index("Relationships: ")  # FN033 revised prefix; state line follows
    assert i_content < i_agents < i_rel  # content -> participations -> relationship states


def test_agent_type_in_parentheses_after_label():
    # TSK39 (4.4): sections b) and g) show "label (type)"
    service, project, nm = make_project()
    CreateAgentUseCase(service).execute(lb="Alice", typ="Character")
    CreateAgentUseCase(service).execute(lb="Key", typ="Artefact")
    html = PreviewService.build_preview_html(project, nm)
    assert '<li><a href="#agent-' in html and "Alice (Character)</a></li>" in html
    assert "Key (Artefact)" in html
    assert '<h3 id="agent-' in html and ">Key (Artefact)</h3>" in html


def test_relationship_states_rendered_under_their_anchor_block():
    service, project, nm = make_project()
    start = start_block(nm)
    s1 = add_block(nm, "Scene", "S1")
    s2 = add_block(nm, "Scene", "S2")
    TransitionService.create_transition(nm, start.id, s1.id)
    TransitionService.create_transition(nm, s1.id, s2.id)
    JourneySequenceService.recompute_all(nm)
    a1 = CreateAgentUseCase(service).execute(lb="Alice")
    a2 = CreateAgentUseCase(service).execute(lb="Bob")
    nm.participation.append(Participation(id=nm.get_next_id('participation'), block_id=s1.id, agent_id=a1.id))
    nm.participation.append(Participation(id=nm.get_next_id('participation'), block_id=s1.id, agent_id=a2.id))
    st = CreateRelationshipStateUseCase(service).execute(
        "allied", "evolution", s1.id, [a1.id, a2.id], note="state note", content="state content")
    html = PreviewService.build_preview_html(project, nm)
    i_s1 = html.index(f'id="block-{s1.id}"')
    i_s2 = html.index(f'id="block-{s2.id}"')
    seg = html[i_s1:i_s2]  # the anchor block's section, up to the next block
    assert "evolution : allied (Alice, Bob)" in seg  # inside the note anchor <a>
    assert f'#note-relationship-state-{st.id}' in seg
    assert "state content" in seg


def test_orphan_blocks_are_blocks_without_any_transition():
    service, project, nm = make_project()
    start = start_block(nm)
    s1 = add_block(nm, "Scene", "S1")
    TransitionService.create_transition(nm, start.id, s1.id)
    orphan = add_block(nm, "Scene", "Orphan1")  # attached, no transition at all
    # a second journey with its own orphan: scoped out when the journey filter is on
    j2 = Journey(id=nm.get_next_id('journey'), lb="J2", default=False)
    nm.journey.append(j2)
    orphan2 = add_block(nm, "Scene", "Orphan2", journey_id=j2.id)
    html_all = PreviewService.build_preview_html(project, nm)
    i_orph = html_all.index("<h2>Orphan blocks</h2>")
    i_agents = html_all.index('<h2 id="agents">')
    seg = html_all[i_orph:i_agents]
    assert "Orphan1 (Scene)" in seg
    assert "Orphan2 (Scene)" in seg
    assert "S1 (Scene)" not in seg  # connected block is not an orphan
    # journey filter on j1: orphans scoped to j1
    html_j1 = PreviewService.build_preview_html(project, nm, journey=nm.journey[0])
    seg1 = html_j1[html_j1.index("<h2>Orphan blocks</h2>"):html_j1.index('<h2 id="agents">')]
    assert "Orphan1 (Scene)" in seg1
    assert "Orphan2" not in html_j1


def test_unreachable_branch_marked_and_rendered_after_the_flow():
    service, project, nm = make_project()
    start = start_block(nm)
    s1 = add_block(nm, "Scene", "S1")
    TransitionService.create_transition(nm, start.id, s1.id)
    u1 = add_block(nm, "Scene", "U1")
    u2 = add_block(nm, "Scene", "U2")
    TransitionService.create_transition(nm, u1.id, u2.id)  # chain not connected to Start
    JourneySequenceService.recompute_all(nm)
    html = PreviewService.build_preview_html(project, nm)
    marker = "Branch not connected to the Start block"
    assert marker in html
    i_s1 = html.index(f'id="block-{s1.id}"')
    i_marker = html.index(marker)
    i_u1 = html.index(f'id="block-{u1.id}"')
    i_u2 = html.index(f'id="block-{u2.id}"')
    assert i_s1 < i_marker < i_u1 < i_u2


def test_journey_filter_renders_only_that_journey():
    service, project, nm = make_project()
    j1 = nm.journey[0]
    j2 = Journey(id=nm.get_next_id('journey'), lb="J2", default=False)
    nm.journey.append(j2)
    b_j2 = add_block(nm, "Scene", "OnlyJ2", journey_id=j2.id)
    html_all = PreviewService.build_preview_html(project, nm)
    assert f'id="journey-{j1.id}"' in html_all and f'id="journey-{j2.id}"' in html_all
    assert f'id="block-{b_j2.id}"' in html_all
    html_j1 = PreviewService.build_preview_html(project, nm, journey=j1)
    assert f'id="journey-{j1.id}"' in html_j1
    assert f'id="journey-{j2.id}"' not in html_j1
    assert f'id="block-{b_j2.id}"' not in html_j1


def test_agent_filter_selects_relationship_states_not_blocks_rg077():
    """RG077 (TSK58): in the preview the agent filter acts on the relationship
    states the agent participates in (StateAgent) - the "Relationships:" lines
    are filtered, the blocks are NOT (the filter no longer hides blocks)."""
    from core.models.data_model import StateAgent
    from usecases.relationship_management.create_relationship_state_usecase import CreateRelationshipStateUseCase
    service, project, nm = make_project()
    start = start_block(nm)
    s1 = add_block(nm, "Scene", "S1")
    s2 = add_block(nm, "Scene", "S2")
    TransitionService.create_transition(nm, start.id, s1.id)
    TransitionService.create_transition(nm, s1.id, s2.id)
    a = CreateAgentUseCase(service).execute(lb="Alice")
    b = CreateAgentUseCase(service).execute(lb="Bob")
    nm.participation.append(Participation(id=nm.get_next_id('participation'), block_id=s1.id, agent_id=b.id))
    # Alice participates in a state anchored on S2 (which she does NOT participate in as a block)
    st_a = CreateRelationshipStateUseCase(service).execute("for Alice", "evolution", s2.id, [a.id])
    st_b = CreateRelationshipStateUseCase(service).execute("for Bob", "evolution", s1.id, [b.id])
    html = PreviewService.build_preview_html(project, nm, agent_id=a.id)
    # blocks are all still rendered (RG077: the filter does not hide blocks in the preview)
    assert f'id="block-{start.id}"' in html
    assert f'id="block-{s1.id}"' in html
    assert f'id="block-{s2.id}"' in html
    # only Alice's state is rendered as a Relationships line
    assert "for Alice" in html
    assert "for Bob" not in html
    # no agent filter: both states rendered
    html_all = PreviewService.build_preview_html(project, nm)
    assert "for Alice" in html_all and "for Bob" in html_all


def test_journey_filter_hides_states_anchored_outside_the_journey_rg075():
    """RG075: with the journey filter active, the states anchored to blocks
    outside the filtered journey are not rendered in the preview."""
    from usecases.relationship_management.create_relationship_state_usecase import CreateRelationshipStateUseCase
    service, project, nm = make_project()
    start = start_block(nm)
    s1 = add_block(nm, "Scene", "S1")
    j2 = Journey(id=nm.get_next_id('journey'), lb="J2", default=False)
    nm.journey.append(j2)
    s2 = add_block(nm, "Scene", "S2", journey_id=j2.id)  # only in J2
    st1 = CreateRelationshipStateUseCase(service).execute("in J1", "evolution", s1.id, [])
    st2 = CreateRelationshipStateUseCase(service).execute("in J2", "evolution", s2.id, [])
    html = PreviewService.build_preview_html(project, nm, journey=nm.journey[0])
    assert "in J1" in html and "in J2" not in html
    # RG064: agent filter intersected with the journey filter
    a = CreateAgentUseCase(service).execute(lb="Alice")
    from core.models.data_model import StateAgent
    nm.state_agent.append(StateAgent(id=nm.get_next_id('state_agent'), state_id=st2.id, agent_id=a.id))
    html_both = PreviewService.build_preview_html(project, nm, journey=nm.journey[0], agent_id=a.id)
    assert "in J2" not in html_both  # st2 is outside J1 -> hidden despite the agent link


def test_html_escaping_of_labels_and_contents():
    service, project, nm = make_project()
    add_block(nm, "Scene", lb="<script>alert(1)</script>", content="a<b>&c")
    html = PreviewService.build_preview_html(project, nm)
    assert "<script>alert(1)</script>" not in html
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in html
    assert "a&lt;b&gt;&amp;c" in html


def test_note_index_resolves_note_anchors():
    service, project, nm = make_project()
    b = add_block(nm, "Scene", "Noted", note="block note")
    a = CreateAgentUseCase(service).execute(lb="Alice", note="agent note")
    html = PreviewService.build_preview_html(project, nm)
    assert f'#note-block-{b.id}' in html
    assert f'#note-agent-{a.id}' in html
    index = PreviewService.build_note_index(project, nm)
    assert index[f'#note-block-{b.id}'] == "block note"
    assert index[f'#note-agent-{a.id}'] == "agent note"


def test_preview_never_marks_the_project_as_modified():
    service, project, nm = make_project()
    add_block(nm, "Scene", "S1")
    service.set_modified(False)
    PreviewService.build_preview_html(project, nm)
    PreviewService.build_preview_html(project, nm, journey=nm.journey[0], agent_id=None)
    PreviewService.build_note_index(project, nm)
    assert service.is_modified is False
