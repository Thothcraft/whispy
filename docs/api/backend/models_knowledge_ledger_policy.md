# `models.knowledge_ledger_policy`

<small>`models/knowledge_ledger_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/knowledge_ledger_policy.py)</small>

Stable slot and rendering policy for ``knowledge_ledger.v1`` facts.

This module is intentionally pure so models, prompt projections, and tests can
share one contract without importing database or runtime code.

**`PROFILE_CHARACTER_BUDGET`** = `2400`

**`LEDGER_SCHEMA_VERSION`** = `'knowledge_ledger.v1'`

**`PLAYBOOK_INDEX_CHARACTER_BUDGET`** = `800`

**`PLAYBOOK_HANDLE_CHARACTER_LIMIT`** = `360`

**`PROFILE_LINE_CHARACTER_LIMIT`** = `360`

**`LEDGER_SLOT_BY_LEGACY_PREDICATE`** = `{'resides_in': 'home_city', 'works_at': 'employer', 'age_years': 'age_years'}`

**`_SLOT_TOKEN_PATTERN`** = `re.compile('[^a-z0-9]+')`

**`_SLOT_BY_NAME`** = `{definition.name: definition for definition in LEDGER_SLOT_DEFINITIONS}`

**`_SLOT_ALIASES`** = `{alias: definition.name for definition in LEDGER_SLOT_DEFINITIONS for alias in (definition.name, *definition.aliases)}`

**`LEDGER_AUTHORITY_RANK`** = `{'direct_user_statement': 600, 'explicit_remember': 600, 'onboarding': 500, 'agent_reusable_conclusion': 400, 'daily_rec`


## class `LedgerSlotDefinition`

Decorators: `dataclass(frozen=True)`

- **`name`** = `str`
- **`renderer_order`** = `int`
- **`aliases`** = `tuple[str, ...]`

## Functions

### `normalize_slot_token(value: str) -> str`

Normalize spelling only; this does not admit an unknown slot.

### `normalize_playbook_handle(value: Any) -> str`

Collapse a playbook description to one compact, single-line handle.

### `canonicalize_ledger_slot(value: Optional[str], *, strict: bool = True) -> Optional[str]`

Return one released canonical slot name.

Unknown slots fail new writes in strict mode. Read projections use
``strict=False`` so historic/future names remain stored but do not enter a
prompt under an invented ordering contract.

### `is_prompt_memory_visible(memory: Any) -> bool`

Rejected, locked, and invalidated rows stay out of prompt intake.

### `is_prompt_memory_eligible(memory: Any) -> bool`

Chat's shared admission policy, without database or vector dependencies.

Legacy rows retain chat's compatibility intake. Canonical ledger documents,
triggers, third-party facts and unconfirmed inferences never become self-facts.
The persisted kind and scope values also accept their string-backed enums.

### `ledger_authority_rank(reason: Any) -> int`

### `select_profile_slot_winners(rows: Iterable[Any]) -> list[tuple[str, Any]]`

Choose exactly one current fact per canonical slot.

Authority wins first, then newest fact at the same authority, then explicit
curation weight and stable row identity. Renderer order is independent of
curation, keeping prompt diffs deterministic.

### `render_bounded_profile(rows: Iterable[Any], *, character_budget: int = PROFILE_CHARACTER_BUDGET) -> str`

## Internal functions

### `_row_timestamp(row: Any) -> float`

### `_row_identity(row: Any) -> str`

### `_winner_key(row: Any) -> tuple[int, float, int, str]`
