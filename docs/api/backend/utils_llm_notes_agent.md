# `utils.llm.notes_agent`

<small>`utils/llm/notes_agent.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/notes_agent.py)</small>

Agentic meeting notes on the shaped harness: read-only tools, then a terminal submit.

The loop is transport-agnostic (``complete`` performs one provider turn) so the
owner lab can replay it against a snapshot. Production binds the conv-structure
gateway lane through :func:`langchain_complete`.

Budget: :func:`utils.llm.notes_agent_policy.plan_notes_agent` sets turns, tool
calls, an estimated-cost cap and a wall-clock point after which the next turn
must submit. Over-budget lookups are answered with "submit now" and the next
turn is forced to ``submit_notes``. Submissions are normalized from the schema's
declared aliases, then checked; the harness send-back budget returns a submission
once per failure class (format, content, evidence) and anything later is repaired
and accepted.

**`FEATURE`** = `'conversation_notes_agent'`

**`MAX_COMPLETION_TOKENS`** = `6000`

**`MAX_ARGUMENT_BYTES`** = `65536`

**`REJECTION_HEADROOM_SECONDS`** = `30.0`

**`EVIDENCE`** = `'evidence'`

**`SEND_BACKS`** = `{FORMAT: 1, 'content': 1, EVIDENCE: 1}`

**`RUNS`** = `PromCounter('omi_notes_agent_runs_total', 'Agentic notes runs by how they ended', ['stop'])`

**`FORCED_RUNS`** = `PromCounter('omi_notes_agent_forced_runs_total', 'Agentic notes runs that required a system-directed submit turn', ['rea`

**`DECISIONS`** = `PromCounter('omi_notes_agent_decisions_total', 'Agentic notes eligibility decisions', ['reason'])`

**`TOOL_USE`** = `PromCounter('omi_notes_agent_tool_use_total', 'Agentic notes read-tool calls by tool', ['tool'])`

**`REFUSED_LOOKUPS`** = `PromCounter('omi_notes_agent_refused_lookups_total', 'Read lookups refused beyond the run cap', ['tool'])`

**`DUPLICATE_LOOKUPS`** = `PromCounter('omi_notes_agent_duplicate_lookups_total', 'Identical read lookups in one run', ['tool'])`

**`REPAIRS`** = `PromCounter('omi_notes_agent_repairs_total', 'Static repairs and rejections of submissions', ['kind'])`

**`TOKENS`** = `PromCounter('omi_notes_agent_tokens_total', 'Agentic notes tokens', ['kind'])`

**`TOOL_CALLS`** = `Histogram('omi_notes_agent_tool_calls', 'Read-tool calls per agentic notes run', buckets=(0, 1, 2, 3, 5, 8, 12, 15, 20))`

**`TURNS`** = `Histogram('omi_notes_agent_turns', 'Model turns per agentic notes run', buckets=(1, 2, 3, 4, 5, 7, 9, 12))`

**`COST`** = `Histogram('omi_notes_agent_estimated_cost_usd', 'Estimated marginal token cost per agentic notes run', buckets=(0.001, 0`

**`CACHE_RATIO`** = `Histogram('omi_notes_agent_cache_hit_ratio', 'Cached share of input tokens per agentic notes run', buckets=(0.0, 0.1, 0.`

**`LATENCY`** = `Histogram('omi_notes_agent_latency_seconds', 'Agentic notes wall time', buckets=(5, 10, 15, 20, 30, 45, 60, 90, 120, 180`


## class `CompletionTurn`

One provider turn, normalized. ``tool_calls`` items are ``{id, name, arguments}``.

Decorators: `dataclass`

- **`content`** = `str`
- **`tool_calls`** = `list[dict[str, Any]]`
- **`prompt_tokens`** = `int`
- **`cached_tokens`** = `int`
- **`completion_tokens`** = `int`

## class `Toolbox(Protocol)`

### `names(self) -> frozenset[str]`

`@property`

### `async call(self, name: str, arguments: Mapping[str, Any]) -> Any`

## class `NotesAgentResult`

Decorators: `dataclass`

- **`submission`** = `Optional[dict[str, Any]]`
- **`stop`** = `str`
- **`turns`** = `int`
- **`tool_calls`** = `int`
- **`duplicate_lookups`** = `int`
- **`refused_lookups`** = `int`
- **`prompt_tokens`** = `int`
- **`cached_tokens`** = `int`
- **`completion_tokens`** = `int`
- **`cost_usd`** = `float`
- **`latency_seconds`** = `float`
- **`forced`** = `bool`
- **`force_reason`** = `Optional[str]`
- **`rejections`** = `list[str]`
- **`repairs`** = `list[str]`
- **`tools`** = `Counter`

### `cache_ratio(self) -> float`

`@property`

## Functions

### `notes_agent_mount(budget: NotesAgentBudget, owner: Mapping[str, Any], context_window: Optional[ContextWindow] = None) -> Mount`

### `async run_notes_agent(*, owner: Mapping[str, Any], seed: Mapping[str, Any], complete: Complete, toolbox: Toolbox, budget: NotesAgentBudget, transcript_words: int, task_intelligence_capture: bool = False, prefetched_evidence: int = 0, prefetched_lookups: Mapping[str, Any] | None = None, open_tasks: Sequence[Any] = (), owner_names: Sequence[str] = (), naming_leads: Sequence[str] = (), clock: Callable[[], float] = time.monotonic, contract_v2: bool = False, transcript_segment_ids: Sequence[str] = (), uid: str | None = None, identity: NotesIdentity | None = None) -> NotesAgentResult`

### `record_decision(reason: str) -> None`

### `record_run(result: NotesAgentResult) -> None`

### `langchain_complete(model: Any, *, cache_options: Optional[Mapping[str, Any]] = None, cache_key: Optional[str] = None) -> Complete`

One conv-structure gateway turn through the notes model (usage callbacks preserved).

## Internal functions

### `_lookup_arguments(call: Mapping[str, Any]) -> dict[str, Any]`

### `_lookup_key(name: str, arguments: Mapping[str, Any]) -> str`

### `_force_submit_choice() -> dict[str, Any]`

### `_tool_reply(call: Mapping[str, Any], body: Mapping[str, Any]) -> dict[str, Any]`

### `_review_submission(arguments: dict[str, Any], *, transcript_words: int, task_intelligence_capture: bool = False, lookups_missing: int, may_reject: bool, send_backs: SendBackBudget, naming_leads: Sequence[str] = (), contract_v2: bool = False, identity: NotesIdentity | None = None) -> tuple[list[Problem], Optional[dict[str, Any]]]`

``(problems sent back, None)`` or ``([], accepted payload)``.

### `_final_repairs(submission: dict[str, Any], open_tasks: Sequence[Any], owner_names: Sequence[str]) -> tuple[dict[str, Any], list[str]]`

### `_usage(response: Any) -> tuple[int, int, int]`
