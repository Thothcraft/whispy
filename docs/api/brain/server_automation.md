# `server.automation`

<small>`server/automation.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/automation.py)</small>

Brain-side automation engine (§17).

Automation evaluation lives in **Brain**: it is the reasoning/orchestration
layer, so rules keep firing while control surfaces (Portal, apps) are
offline. Rules are declarative: ``{"when": {...}, "then": {...}}`` — no
executable code is stored or evaluated. The engine is edge-triggered: a
rule fires only on a false→true transition of its ``when`` clause, with
an optional per-rule cooldown. Evaluation runs against a context
snapshot — the automation never touches sensors or models directly.

``AutomationEngine`` is the pure evaluator; ``PersistentAutomation``
(below) is the production runtime that keeps rule state, executions and
action requests durable in the DB and dispatches to Thoth nodes.

## class `AutomationEngine`

Evaluates declarative rules against a context snapshot.

### `__init__(self, actuate: Optional[Callable[[str, Dict[str, Any]], Dict[str, Any]]] = None)`

### `add_rule(self, rule: Dict[str, Any]) -> Dict[str, Any]`

### `remove_rule(self, name: str) -> bool`

### `list_rules(self) -> List[Dict[str, Any]]`

### `evaluate(self, snapshot: Dict[str, Any]) -> List[Dict[str, Any]]`

Fire rules whose ``when`` matches the snapshot's states.

**Internal methods**

### `_record_only(actuator_id: str, command: Dict[str, Any]) -> Dict[str, Any]`

`@staticmethod`

### `_contains(value: Any, needle: Any) -> bool`

`@staticmethod`

``contains`` comparator — dict-subset / list-membership /
case-insensitive substring, falling back to equality.

### `_cmp(value: Any, bound: Any, op: str) -> bool`

`@staticmethod`

Numeric comparison against scalars or single-field dicts
({distance_m}, {est_m}…) — used by min/max thresholds.

### `_expr_ctx(states: List[Dict[str, Any]]) -> Dict[str, float]`

`@staticmethod`

Flatten live states into numeric identifiers for the whispy
rule language. ``proximity.v1 {distance_m: 7.2}`` exposes
``proximity_v1_distance_m`` and ``<entity>_proximity_v1_distance_m``;
scalar/bool states expose the bare ``key`` name. Non-numeric
leaves are skipped — whispy treats unknown names as NaN.

### `_matches(self, when: Dict[str, Any], states: List[Dict[str, Any]]) -> bool`

## class `PersistentAutomation`

Production automation runtime for one user.

Wraps :class:`AutomationEngine` with DB-backed state so edge-trigger
latches and cooldown clocks survive restarts, every firing is
recorded as an :class:`AutomationExecution`, and every action is a
durable, idempotent :class:`ActionRequest` dispatched to the owning
Thoth node.

### `__init__(self, db, user_id: int)`

### `evaluate(self, snapshot: Dict[str, Any], trigger: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]`

Evaluate rules against the snapshot; persist everything.

**Internal methods**

### `_actuate(self, actuator_id: str, command: Dict[str, Any]) -> Dict[str, Any]`

Create the execution + durable ActionRequest, then dispatch.

### `_persist_states(self) -> None`

## Functions

### `evaluate_user_rules(db, user_id: int, trigger: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]`

Load the user's context snapshot and evaluate all enabled rules.

This is the event-driven entry point: called from the context
state/event path so automation fires without any manual
``POST /v1/automation/evaluate`` — and while every control surface
is offline.
