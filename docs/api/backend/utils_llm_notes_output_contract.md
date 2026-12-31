# `utils.llm.notes_output_contract`

<small>`utils/llm/notes_output_contract.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/notes_output_contract.py)</small>

Deterministic checks and repairs for a ``submit_notes`` payload. Pure: no I/O.

Each problem carries its failure class (``format`` or ``content``; the agent adds
``evidence``). The harness :class:`~utils.llm.shaped_agent.SendBackBudget` returns a
submission once per class; after that it is repaired here instead, so a format slip
never costs the owner their notes. Near-miss keys (``body`` for ``body_markdown``) are
normalized by the harness from the schema's declared aliases before these checks run.

**`_ACTION_HEADING`** = `re.compile('^\\W*(action[\\s-]*items?|next[\\s-]*steps?|to[\\s-]*dos?|todos?|follow[\\s-]*ups?|tasks?|open\\s+items|take`

**`_TOP_BULLET`** = `re.compile('^[-*+] \\S', re.MULTILINE)`

**`_NESTED_BULLET`** = `re.compile('^(?: {2,}|\\t+)[-*+] \\S', re.MULTILINE)`

**`_WORD`** = `re.compile("[\\w'’-]+")`

**`NESTING_MIN_WORDS`** = `1500`

**`LENGTH_TOLERANCE`** = `1.25`

**`DUPLICATE_TASK_OVERLAP`** = `0.8`

**`FORMAT`** = `'format'`

**`CONTENT`** = `'content'`

**`_ROLE_PREFIX`** = `re.compile('^(?:the|a|an|other|another|one|some|unknown|unnamed)\\b', re.IGNORECASE)`

**`TITLE_MAX_CHARS`** = `70`

**`TITLE_MAX_WORDS`** = `10`

**`OUTPUT_RULES`** = `"OUTPUT CONTRACT\n- Return a specific title of at most 70 characters and 10 words. Never put the account owner's name in`


## class `NotesCheck`

Decorators: `dataclass`

- **`findings`** = `list[Problem]`
- **`repairs`** = `list[str]`

### `problems(self) -> list[str]`

`@property`

### `ok(self) -> bool`

`@property`

### `add(self, kind: str, message: str) -> None`

## Functions

### `body_words(sections: Iterable[Mapping[str, Any]]) -> int`

### `nested_bullet_count(body: str) -> int`

### `is_action_heading(heading: str) -> bool`

### `is_named(name: str) -> bool`

A participant entry must carry a name, not a role description ("Other attendee", "David's partner").

### `duplicates_open_task(description: str, open_tasks: Sequence[Any]) -> bool`

### `check_notes(submission: Mapping[str, Any], *, transcript_words: int, contract_v2: bool = False, identity: NotesIdentity | None = None) -> NotesCheck`

Problems the model should fix itself on its first submission.

### `repair_notes(submission: Mapping[str, Any], *, open_tasks: Sequence[Any], owner_names: Sequence[str] = ()) -> tuple[dict[str, Any], list[str]]`

Static repairs applied to every accepted submission. Returns ``(payload, repairs)``.

### `repair_contract(submission: Mapping[str, Any], *, transcript_words: int, open_tasks: Sequence[Any] = (), owner_names: Sequence[str] = (), transcript_segment_ids: Iterable[str] = (), identity: NotesIdentity | None = None) -> tuple[dict[str, Any], list[str]]`

Same bounded, model-free repairs for every v2 arm. Never invent missing coverage.

A floor violation is observable and eligible for the agent's content send-back.
Static repair preserves a grounded short note rather than padding it with fiction.

### `enforce_output_contract(structured: Any, *, transcript_words: int, transcript_segment_ids: Iterable[str], owner_names: Sequence[str] = (), open_tasks: Sequence[Any] = (), title_people: Sequence[str] = (), identity: NotesIdentity | None = None) -> NotesCheck`

Validate and repair the parsed artifact including visible Markdown citations.

### `finish_notes_contract(structured: Any, *, prefix: Any, uid: str | None, words: int, rich_mode: bool, inputs: Mapping[str, Any]) -> Any`

Shadow validates a copy; serving mutates only the cohort's artifact. Zero model calls.

### `record_identity_repair() -> None`

## Internal functions

### `_tokens(text: str) -> set[str]`

### `_finish_identity(structured: Any, prefix: Any, inputs: Mapping[str, Any]) -> Any`
