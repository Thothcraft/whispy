# `utils.llm.known_spellings`

<small>`utils/llm/known_spellings.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/known_spellings.py)</small>

Bounded spelling hints, loaded lazily once per conversation processing run.

**`MAX_TERMS`** = `60`

**`MAX_CHARACTERS`** = `1500`

**`MAX_PEOPLE_READ`** = `200`

**`_SINGLE_TOKEN_NOISE`** = `frozenset('a an the and but or not yes no okay ok yeah yep nope uh um hmm mhmm mm mmm just because like so very really n`

**`_HEADER`** = `'Known spellings\nUse these canonical spellings in titles, overviews, action items and memories only when the transcript`

**`_P`** = `ParamSpec('_P')`

**`_T`** = `TypeVar('_T')`


## Functions

### `enabled() -> bool`

### `spelling_context_run(fn: Callable[_P, _T]) -> Callable[_P, _T]`

Share reads across nested summary/app/memory steps, without a global user cache.

### `render_known_spellings(vocabulary, people) -> str`

Pure formatter; preserve whole canonical spellings and cap the entire block.

### `conversation_known_spellings(uid: str) -> str`

### `reuse_people_for_spellings(uid: str, people) -> None`

Reuse a full People read already performed by speaker resolution in this run.

### `trusted_people_spellings(people) -> list[dict[str, Any]]`

Names with stored user evidence. The verifier and the spelling prompt share this filter.

### `conversation_people_names(uid: str) -> list[dict[str, Any]]`

Share the bounded trusted contact read with the v2 notes spelling packet.

## Internal functions

### `_name(value) -> str`

### `_people_spellings(uid: str)`

### `_trusted_people_spellings(people) -> list[dict[str, Any]]`

Accept stored user evidence, never inferred confidence or creation timestamps.
