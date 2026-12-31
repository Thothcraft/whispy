# `utils.open_loops.card`

<small>`utils/open_loops/card.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/open_loops/card.py)</small>

Self-contained Review cards for open loops.

A card must survive without any surrounding UI: the question names who and what
happened in recognizable words, the context line says where it came from
(conversation title + weekday) and why now (due date or "no follow-up since
…"). The deterministic template works without a model; an optional single
cheap-model polish call rewords the same facts behind the same interface and
every failure keeps the template. No relationship, medical or legal inference
is ever made — the templates only restate supplied facts.

**`QUESTION_MAX_CHARS`** = `140`

**`COMBINED_MAX_CHARS`** = `180`

**`TITLE_MAX_CHARS`** = `32`

**`WHAT_MAX_CHARS`** = `90`

**`WHO_MAX_CHARS`** = `30`

**`NO_FOLLOW_UP_AFTER_DAYS`** = `2`

**`ALLOWED_KINDS`** = `('owed_to_user', 'own_commitment', 'issue_or_blocker')`

**`_FORBIDDEN_JARGON`** = `('open loop', 'extraction', 'schema', 'action item', 'loop_id', 'task_id')`

**`_WEEKDAYS`** = `('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')`

**`POLISH_INSTRUCTIONS`** = `'You polish one card for a personal AI assistant\'s daily Review screen. The owner\nanswers the card with Done / Remind `


## class `OpenLoopCard`

Decorators: `dataclass(frozen=True)`

- **`question`** = `str`
- **`context_line`** = `str`
- **`source_ref`** = `str`
- **`polished`** = `bool`

### `combined_chars(self) -> int`

`@property`

### `as_payload(self) -> dict[str, Any]`

## Functions

### `build_card(loop: Mapping[str, Any], *, tz: Optional[str], now: Optional[datetime] = None) -> OpenLoopCard`

The deterministic template card; no model, no I/O.

### `llm_polisher(uid: str) -> Optional[Callable[[OpenLoopCard, Mapping[str, Any]], Optional[OpenLoopCard]]]`

The optional single-call polish, or None while the switch is off.

The model client is built lazily by ``get_llm`` on the first polish call.

### `build_review_card(loop: Mapping[str, Any], *, tz: Optional[str], now: Optional[datetime] = None, polisher: Optional[Callable[[OpenLoopCard, Mapping[str, Any]], Optional[OpenLoopCard]]] = None) -> OpenLoopCard`

Template card, optionally reworded by one polish call.

Any polish failure — exception, malformed JSON, or a candidate that breaks
the self-contained rules — keeps the deterministic template.

## Internal functions

### `_zone(tz: Optional[str]) -> ZoneInfo`

### `_as_datetime(value: Any) -> Optional[datetime]`

### `_as_date(value: Any) -> Optional[date]`

### `_weekday(value: Any, tz: Optional[str]) -> str`

### `_clip(text: str, limit: int) -> str`

### `_lead_in(what: str) -> str`

Lowercase a verb-led phrase after "Did you/anyone/{who} ".

An all-caps first word is an acronym, not a sentence verb; keep it.

### `_source_title(loop: Mapping[str, Any]) -> str`

### `_due_text(loop: Mapping[str, Any], tz: Optional[str], today: date) -> Optional[str]`

### `_last_activity(loop: Mapping[str, Any]) -> Any`

### `_why_now(loop: Mapping[str, Any], tz: Optional[str], today: date) -> str`

### `_what(loop: Mapping[str, Any]) -> str`

### `_question(loop: Mapping[str, Any]) -> str`

The question body without the trailing question mark.

### `_task_clause(loop: Mapping[str, Any]) -> str`

The "(your task from Thu)" tail a strongly task-linked card carries.

It is what makes the question self-evidently about the tracked task, so a
Done answer can complete it (see ``store.card_view`` / the service's
completion gate). Only the strong-link shape (``related_task`` with an
``opened_on`` day) carries it; the ask-only fallback task title does not.

### `_acceptable(card: OpenLoopCard) -> bool`
