# `utils.conversations.action_item_validity`

<small>`utils/conversations/action_item_validity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/action_item_validity.py)</small>

Narrow, conservative reference checks over extraction evidence; no model calls.

**`VALIDITY_MODE_ENV`** = `'ACTION_ITEM_VALIDITY_MODE'`

**`VALIDITY_SERVE_PERCENT_ENV`** = `'ACTION_ITEM_VALIDITY_MODE_SERVE_PERCENT'`

**`VALIDITY_SERVE_UID_SHA256S_ENV`** = `'ACTION_ITEM_VALIDITY_MODE_SERVE_UID_SHA256S'`

**`_PLACEHOLDER`** = `re.compile('\\b(?:speaker\\s*\\d+|the other (?:speaker|person|one)|another speaker)\\b', re.I)`

**`_DEICTIC_ONLY`** = `re.compile('^(?:send|email|share|bring|move|put|do|review|check|follow up on)\\s+(?:it|this|that|them)(?:\\s+(?:here|the`

**`_EXPLICIT_TARGET`** = `re.compile('\\b(?:speaker\\s*\\d+|the other (?:speaker|person|one)|another speaker)\\s+(?:means|refers to)\\s+|\\b(?:ask`

**`_SUBJECT_REFERENCE`** = `re.compile('^(?:speaker\\s*\\d+|the other (?:speaker|person|one)|another speaker)\\s+(?:to\\s+)?(?:send|email|share|brin`

**`_GENERIC`** = `frozenset('i me my you your he him his she her we us our they their it this that them here there the a an to for of on i`


## Functions

### `field(item: Any, name: str) -> Any`

### `unresolved_reference(description: str | None, *, context: str = '', source_texts: Sequence[str] = ()) -> str | None`

Abstain when context may resolve the reference; names are never identity proof.

This is a recall-protecting heuristic, not an assertion of semantic accuracy.
Speaker identity stays with the shared capture projection; this policy does
not infer a task's subject or counterpart from the speaking voice.

### `select_valid_items(uid: str, items: Sequence[Any], *, transcript_segments: Sequence[Any] = ()) -> list[Any]`

Run after V2 selection. Shadow never mutates candidates or serving output.

## Internal functions

### `_meaningful(text: str) -> set[str]`
