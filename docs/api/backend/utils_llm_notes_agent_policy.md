# `utils.llm.notes_agent_policy`

<small>`utils/llm/notes_agent_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/notes_agent_policy.py)</small>

Who gets agentic meeting notes, and how much they may spend. No I/O beyond env reads.

One function, :func:`plan_notes_agent`, decides both questions so the gate and
the budget can never disagree. Everything that does not qualify keeps the
existing one-shot notes call unchanged.

Controls (read per call, never at import):

- ``CONVERSATION_NOTES_AGENT_ENABLED``: kill switch, default on. ``false``/``off``/``0``
  returns every conversation to the one-shot path.
- ``CONVERSATION_NOTES_AGENT_LOOKUP_EFFICIENCY_ENABLED``: default on. Off restores
  legacy lookup charging, tool schema, prompt, packet and investigation floor.

**`FLAG`** = `'CONVERSATION_NOTES_AGENT_ENABLED'`

**`LOOKUP_EFFICIENCY`** = `'CONVERSATION_NOTES_AGENT_LOOKUP_EFFICIENCY_ENABLED'`

**`AGENT_MIN_WORDS`** = `1500`

**`MEETING_MIN_WORDS`** = `300`

**`MAX_COST_USD`** = `0.02`

**`DEADLINE_SECONDS`** = `120.0`

**`FORCE_SUBMIT_AFTER_SECONDS`** = `75.0`

**`PRICE_PROVIDER`** = `'openai'`

**`PRICE_MODEL`** = `'gpt-6-luna'`

**`INPUT_USD_PER_MILLION`** = `0.1`

**`CACHED_INPUT_USD_PER_MILLION`** = `0.01`

**`OUTPUT_USD_PER_MILLION`** = `0.6`


## class `NotesAgentBudget`

Decorators: `dataclass(frozen=True)`

- **`max_turns`** = `int`
- **`max_tool_calls`** = `int`
- **`min_tool_calls`** = `int`
- **`max_cost_usd`** = `float`
- **`deadline_seconds`** = `float`
- **`force_submit_after_seconds`** = `float`

## class `NotesAgentDecision`

Decorators: `dataclass(frozen=True)`

- **`run`** = `bool`
- **`reason`** = `str`
- **`budget`** = `Optional[NotesAgentBudget]`

## Functions

### `enabled() -> bool`

### `lookup_efficiency_enabled() -> bool`

### `in_cohort(uid: Optional[str], conversation_id: Optional[str]) -> bool`

Permanent full admission (David 2026-11-09 flag rulings).

### `budget_for_words(words: int) -> NotesAgentBudget`

Value-proportional: longer meetings must investigate more, never past ~15 tools or ~2 cents.

### `plan_notes_agent(*, uid: Optional[str], conversation_id: Optional[str], words: int, has_calendar: bool = False, has_call_screen: bool = False, capture_sources: int = 1, transport_ready: bool = True) -> NotesAgentDecision`

The one gate and budget for agentic notes.

``transport_ready`` is false when the notes model cannot carry tools (BYOK,
direct-provider routing): those conversations keep the one-shot call.

### `estimate_cost_usd(prompt_tokens: int, cached_tokens: int, completion_tokens: int) -> float`

Marginal token cost at the conv-structure model's card; an estimate, not an invoice.
