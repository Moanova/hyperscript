# ---------------------------------------------------------------------
# Application  : Hyperscript
# Script       : data_model.py
# Version      : 1
# Date         : 2026-11-10
# Design       : TSC
# Build        : Mistral Vibe
# ---------------------------------------------------------------------
"""
Business data model of Hyperscript (docs/specification/07_data_model-*.json).

Project > NarrativeMap > Block / Transition / Participation / Journey /
Journey_node / Relationship_state / State_transition / StateAgent, with Agent
at project level. A relationship is a chain of relationship states linked by
state transitions (TSK54); there is no standalone Relationship entity anymore.
Entities use integer IDs (unique per type within their container); Project and
NarrativeMap use UUIDs. The project file path is application state, not
business data (FN005): it is kept by ProjectService, never serialized.
"""

from dataclasses import dataclass, field, asdict
from datetime import datetime
from typing import Optional, List, Dict, Any
from uuid import uuid4

# Project file format version (RG010): files without this exact version are
# rejected as incompatible (RG009/RG016: no planoscript migration).
FORMAT_VERSION = "1.0"

BLOCK_TYPES = ["Start", "Scene", "Pivot", "Condition", "End"]
AGENT_TYPES = ["Character", "Artefact"]
STATE_TYPES = ["initial", "evolution", "pivot", "condition", "final"]  # FN037: mirrored in config.json `state_types`


def _to_iso(value):
    return value.isoformat() if isinstance(value, datetime) else value


def _from_iso(value):
    return datetime.fromisoformat(value) if isinstance(value, str) else value


def _entity_to_dict(obj) -> Dict[str, Any]:
    result = asdict(obj)
    for key in ("creation_date_time", "modification_date_time"):
        result[key] = _to_iso(result.get(key))
    return result


def _entity_from_dict(cls, data: Dict[str, Any]):
    data = dict(data)
    for key in ("creation_date_time", "modification_date_time"):
        if key in data:
            data[key] = _from_iso(data[key])
    return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})


def _check_int_id(obj, attrs) -> None:
    for attr in attrs:
        value = getattr(obj, attr)
        if not isinstance(value, int):
            setattr(obj, attr, int(value))


@dataclass
class Agent:
    """Agent of the project (Character or Artefact)."""

    id: int
    lb: str
    typ: str = "Character"  # AGENT_TYPES
    note: Optional[str] = None
    content: Optional[str] = None
    creation_date_time: datetime = field(default_factory=datetime.now)
    modification_date_time: Optional[datetime] = None

    def __post_init__(self):
        _check_int_id(self, ["id"])
        if self.typ not in AGENT_TYPES:
            raise ValueError(f"Invalid Agent.typ: {self.typ}. Must be one of: {AGENT_TYPES}")

    def to_dict(self) -> Dict[str, Any]:
        """Serialize the entity to a JSON-compatible dict."""
        return _entity_to_dict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Agent':
        """Build the entity from its serialized dict (classmethod)."""
        return _entity_from_dict(cls, data)


@dataclass
class Block:
    """Narrative block (TSK39 session 12: the structured condition fields were
    removed from the model to simplify it - a Condition block carries only its
    type, label, note and content)."""

    id: int
    lb: str
    typ: str = "Scene"  # BLOCK_TYPES, chosen at creation and immutable afterwards
    note: Optional[str] = None
    content: Optional[str] = None
    creation_date_time: datetime = field(default_factory=datetime.now)
    modification_date_time: Optional[datetime] = None

    def __post_init__(self):
        _check_int_id(self, ["id"])
        if self.typ not in BLOCK_TYPES:
            raise ValueError(f"Invalid Block.typ: {self.typ}. Must be one of: {BLOCK_TYPES}")

    def to_dict(self) -> Dict[str, Any]:
        """Serialize the entity to a JSON-compatible dict."""
        return _entity_to_dict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Block':
        """Build the entity from its serialized dict (classmethod)."""
        return _entity_from_dict(cls, data)


@dataclass
class Transition:
    """Directed transition between two blocks (block -> block; chaining constrained by the block-type matrix, cycles allowed - RG028)."""

    id: int
    from_block_id: int  # Reference to Block.id
    to_block_id: int  # Reference to Block.id
    note: Optional[str] = None
    creation_date_time: datetime = field(default_factory=datetime.now)
    modification_date_time: Optional[datetime] = None

    def __post_init__(self):
        _check_int_id(self, ["id", "from_block_id", "to_block_id"])

    def to_dict(self) -> Dict[str, Any]:
        """Serialize the entity to a JSON-compatible dict."""
        return _entity_to_dict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Transition':
        """Build the entity from its serialized dict (classmethod)."""
        return _entity_from_dict(cls, data)


@dataclass
class Participation:
    """Participation: an agent present in a block (symmetric, matrix view)."""

    id: int
    block_id: int  # Reference to Block.id
    agent_id: int  # Reference to Agent.id
    note: Optional[str] = None
    creation_date_time: datetime = field(default_factory=datetime.now)
    modification_date_time: Optional[datetime] = None

    def __post_init__(self):
        _check_int_id(self, ["id", "block_id", "agent_id"])

    def to_dict(self) -> Dict[str, Any]:
        """Serialize the entity to a JSON-compatible dict."""
        return _entity_to_dict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Participation':
        """Build the entity from its serialized dict (classmethod)."""
        return _entity_from_dict(cls, data)


@dataclass
class Relationship_state:
    """Relationship state (TSK54): one link of a relationship chain, anchored to
    exactly one narrative block (anchor_block_id, mandatory - RG071); its
    membership in journeys is derived from the anchor block, never stored.
    The state type (RG071/FN037) is read from the configuration list
    `state_types`. Agents participating in the state are linked via StateAgent."""

    id: int
    lb: str
    anchor_block_id: int  # Reference to Block.id (mandatory anchor, RG071)
    typ: str = "evolution"  # STATE_TYPES, read from the configuration list (FN037)
    note: Optional[str] = None
    content: Optional[str] = None
    creation_date_time: datetime = field(default_factory=datetime.now)
    modification_date_time: Optional[datetime] = None

    def __post_init__(self):
        _check_int_id(self, ["id", "anchor_block_id"])
        if self.typ not in STATE_TYPES:
            raise ValueError(f"Invalid Relationship_state.typ: {self.typ}. Must be one of: {STATE_TYPES}")

    def to_dict(self) -> Dict[str, Any]:
        """Serialize the entity to a JSON-compatible dict."""
        return _entity_to_dict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Relationship_state':
        """Build the entity from its serialized dict (classmethod)."""
        return _entity_from_dict(cls, data)


@dataclass
class State_transition:
    """Directed transition between two relationship states (from -> to, RG073).

    Chains branch at pivot/condition states; the sequence of states of a given
    journey is strictly linear and acyclic (RG074)."""

    id: int
    from_state_id: int  # Reference to Relationship_state.id
    to_state_id: int  # Reference to Relationship_state.id
    note: Optional[str] = None
    creation_date_time: datetime = field(default_factory=datetime.now)
    modification_date_time: Optional[datetime] = None

    def __post_init__(self):
        _check_int_id(self, ["id", "from_state_id", "to_state_id"])

    def to_dict(self) -> Dict[str, Any]:
        """Serialize the entity to a JSON-compatible dict."""
        return _entity_to_dict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'State_transition':
        """Build the entity from its serialized dict (classmethod)."""
        return _entity_from_dict(cls, data)


@dataclass
class StateAgent:
    """State-agent association (TSK54 v1.3): an agent participating in a
    relationship state; unique per (state_id, agent_id) tuple (RG071)."""

    id: int
    state_id: int  # Reference to Relationship_state.id
    agent_id: int  # Reference to Agent.id
    creation_date_time: datetime = field(default_factory=datetime.now)
    modification_date_time: Optional[datetime] = None

    def __post_init__(self):
        _check_int_id(self, ["id", "state_id", "agent_id"])

    def to_dict(self) -> Dict[str, Any]:
        """Serialize the entity to a JSON-compatible dict."""
        return _entity_to_dict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'StateAgent':
        """Build the entity from its serialized dict (classmethod)."""
        return _entity_from_dict(cls, data)


@dataclass
class Journey:
    """Journey of the narrative map; exactly one is the default journey (RG039)."""

    id: int
    lb: str
    default: bool = False  # Default journey flag
    note: Optional[str] = None
    creation_date_time: datetime = field(default_factory=datetime.now)
    modification_date_time: Optional[datetime] = None

    def __post_init__(self):
        _check_int_id(self, ["id"])
        if not isinstance(self.default, bool):
            self.default = bool(self.default)

    def to_dict(self) -> Dict[str, Any]:
        """Serialize the entity to a JSON-compatible dict."""
        return _entity_to_dict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Journey':
        """Build the entity from its serialized dict (classmethod)."""
        return _entity_from_dict(cls, data)


@dataclass
class Journey_node:
    """Attachment of a block to a journey (attachment is on blocks, not on transitions - RG041)."""

    id: int
    journey_id: int  # Reference to Journey.id
    block_id: int  # Reference to Block.id
    sequence_order: int  # Rank of the block in the journey sequence (computed by DFS)
    creation_date_time: datetime = field(default_factory=datetime.now)
    modification_date_time: Optional[datetime] = None

    def __post_init__(self):
        _check_int_id(self, ["id", "journey_id", "block_id", "sequence_order"])

    def to_dict(self) -> Dict[str, Any]:
        """Serialize the entity to a JSON-compatible dict."""
        return _entity_to_dict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Journey_node':
        """Build the entity from its serialized dict (classmethod)."""
        return _entity_from_dict(cls, data)


@dataclass
class NarrativeMap:
    """Narrative map: container for blocks, transitions, participations,
    relationship states (+ their transitions and agent links), journeys and
    journey nodes."""

    id: str  # UUID
    lb: str
    creation_date_time: datetime = field(default_factory=datetime.now)
    modification_date_time: Optional[datetime] = None
    active_journey_id: Optional[int] = None  # None = default journey

    block: List[Block] = field(default_factory=list)
    transition: List[Transition] = field(default_factory=list)
    participation: List[Participation] = field(default_factory=list)
    relationship_state: List[Relationship_state] = field(default_factory=list)
    state_transition: List[State_transition] = field(default_factory=list)
    state_agent: List[StateAgent] = field(default_factory=list)
    journey: List[Journey] = field(default_factory=list)
    journey_node: List[Journey_node] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        """Serialize the narrative map (blocks, transitions, journeys, ...) to a dict."""
        return {
            'id': self.id,
            'lb': self.lb,
            'creation_date_time': _to_iso(self.creation_date_time),
            'modification_date_time': _to_iso(self.modification_date_time),
            'active_journey_id': None,  # session state, never persisted
            'block': [b.to_dict() for b in self.block],
            'transition': [t.to_dict() for t in self.transition],
            'participation': [p.to_dict() for p in self.participation],
            'relationship_state': [s.to_dict() for s in self.relationship_state],
            'state_transition': [t.to_dict() for t in self.state_transition],
            'state_agent': [sa.to_dict() for sa in self.state_agent],
            'journey': [j.to_dict() for j in self.journey],
            'journey_node': [n.to_dict() for n in self.journey_node],
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'NarrativeMap':
        """Build the narrative map from its serialized dict (classmethod).

        Legacy files holding a `relationship` list are not migrated (TSK54
        decision): the key is ignored."""
        return cls(
            id=data.get('id'),
            lb=data.get('lb'),
            creation_date_time=_from_iso(data.get('creation_date_time')),
            modification_date_time=_from_iso(data.get('modification_date_time')),
            active_journey_id=None,  # session state, never read from the file
            block=[Block.from_dict(b) for b in data.get('block', [])],
            transition=[Transition.from_dict(t) for t in data.get('transition', [])],
            participation=[Participation.from_dict(p) for p in data.get('participation', [])],
            relationship_state=[Relationship_state.from_dict(s) for s in data.get('relationship_state', [])],
            state_transition=[State_transition.from_dict(t) for t in data.get('state_transition', [])],
            state_agent=[StateAgent.from_dict(sa) for sa in data.get('state_agent', [])],
            journey=[Journey.from_dict(j) for j in data.get('journey', [])],
            journey_node=[Journey_node.from_dict(n) for n in data.get('journey_node', [])],
        )

    def get_active_journey(self) -> Optional['Journey']:
        """Return the active journey; None active_journey_id means the default journey."""
        if self.active_journey_id is not None:
            for j in self.journey:
                if j.id == self.active_journey_id:
                    return j
        for j in self.journey:
            if j.default:
                return j
        return self.journey[0] if self.journey else None

    def get_next_id(self, entity_type: str) -> int:
        """Next available ID for an entity type (IDs are unique per type, not globally)."""
        lists = {
            'block': self.block,
            'transition': self.transition,
            'participation': self.participation,
            'relationship_state': self.relationship_state,
            'state_transition': self.state_transition,
            'state_agent': self.state_agent,
            'journey': self.journey,
            'journey_node': self.journey_node,
        }
        entities = lists.get(entity_type, [])
        existing = {e.id for e in entities}
        return max(existing) + 1 if existing else 1


@dataclass
class Project:
    """Project: id, label, timestamps, agents, narrative maps (single map in the MVP)."""

    id: str  # UUID
    lb: str
    creation_date_time: datetime = field(default_factory=datetime.now)
    modification_date_time: Optional[datetime] = None
    agent: List[Agent] = field(default_factory=list)
    narrative_maps: List[NarrativeMap] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        """Serialize the project (agents, maps, layouts refs) to a dict."""
        return {
            'format_version': FORMAT_VERSION,
            'id': self.id,
            'lb': self.lb,
            'creation_date_time': _to_iso(self.creation_date_time),
            'modification_date_time': _to_iso(self.modification_date_time),
            'agent': [a.to_dict() for a in self.agent],
            'narrative_maps': [nm.to_dict() for nm in self.narrative_maps],
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Project':
        """Build the project from its serialized dict (classmethod)."""
        return cls(
            id=data.get('id'),
            lb=data.get('lb'),
            creation_date_time=_from_iso(data.get('creation_date_time')),
            modification_date_time=_from_iso(data.get('modification_date_time')),
            agent=[Agent.from_dict(a) for a in data.get('agent', [])],
            narrative_maps=[NarrativeMap.from_dict(nm) for nm in data.get('narrative_maps', [])],
        )

    def get_next_id(self, entity_type: str) -> int:
        """Next available ID at project level (agents)."""
        if entity_type == 'agent':
            existing = {a.id for a in self.agent}
            return max(existing) + 1 if existing else 1
        raise ValueError(f"Unknown project-level entity type: {entity_type}")


def new_project_id() -> str:
    """Return a new unique project id (UUID4 string)."""
    return str(uuid4())


def new_narrative_map_id() -> str:
    """Return a new unique narrative map id (UUID4 string)."""
    return str(uuid4())
