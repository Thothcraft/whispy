# `utils.episodes.composer_context`

<small>`utils/episodes/composer_context.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/composer_context.py)</small>

Bounded owner background for episode notes; transcript remains the event authority.

Owner ruling 2026-11-15: all account-owned memory attribution/categories are background.
Uses shared chat quality/lock checks; never another account or deleted data.
Retrieval failure or the one overall deadline omits all memories.

**`_STOP`** = `frozenset('the and for with that this from have about they were will would there their what when your you are was not bu`


## Functions

### `bounded_text(text: str, tokens: int, *, encoding: str = 'o200k_base') -> str`

Bound actual tokenizer tokens; the offline fallback bounds UTF-8 bytes.

### `named_entities(members: Sequence[Mapping[str, Any]]) -> list[str]`

Deterministic name hints, not identity assertions or an LLM entity pass.

Repeated proper nouns/acronyms in speech outrank a single passing mention.
Bound speaker/person names are also hints; names never establish who spoke.

### `retrieval_query(members: Sequence[Mapping[str, Any]]) -> str`

### `composer_memory_eligible(memory: Any) -> bool`

Owner ruling 2026-11-15: attribution is information, never an admission gate.

Reuse chat's quality/paywall predicate. Its separate canonical self-profile
slot predicate is inappropriate for attributed background about other people.
Account ownership and canonical suppression remain enforced by MemoryService.

### `relevant_memories(members: Sequence[Mapping[str, Any]], memories: Sequence[Any], *, uid: str | None = None) -> str`

IDF overlap over <=1000 account-owned candidates; at most 20 attributed background rows.

### `retrieval_queries(members: Sequence[Mapping[str, Any]]) -> list[str]`

At most three deterministic searches; no planning model turn.

### `owner_block(*, owner: str, language: str, timezone: str, profile: Mapping[str, Any], goals: Sequence[Mapping[str, Any]], people: Sequence[Mapping[str, Any]]) -> str`

Only named profile fields, active goals and people already bound to this speech.

### `gather(uid: str, members: Sequence[Mapping[str, Any]], *, owner: str, language: str, timezone: str) -> tuple[str, str]`

One eight-second budget for profile, retrieval, hydration and rendering.

## Internal functions

### `_terms(text: str) -> set[str]`

### `_episode_terms(members: Sequence[Mapping[str, Any]]) -> tuple[set[str], set[str], set[str]]`

### `_memory_data(memory: Any) -> Mapping[str, Any]`

### `_memory_label(data: Mapping[str, Any]) -> str`

### `_search_memories(uid: str, members: Sequence[Mapping[str, Any]], *, budget: Any = None) -> list[Any]`

### `_list_memories(uid: str, budget: Any) -> list[Any]`
