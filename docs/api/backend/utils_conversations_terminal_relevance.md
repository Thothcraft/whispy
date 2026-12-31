# `utils.conversations.terminal_relevance`

<small>`utils/conversations/terminal_relevance.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/terminal_relevance.py)</small>

Total, model-free decisions for lifecycle paths that bypass normal assessment.

Only terminal repair assesses transcript rules. Imports and provisional intake
retain their existing keep policy, explicitly attributed to their owning path.
The decision core uses pure rules and explicit protection callbacks; recording
loads metrics lazily at the persistence boundary.

**`TRANSCRIPT_SOURCES`** = `frozenset({'friend', 'omi', 'fieldy', 'bee', 'plaud', 'frame', 'friend_com', 'apple_watch', 'phone', 'phone_call', 'desk`


## Functions

### `valid_decision(value: Any) -> bool`

### `terminal_decision(row: Mapping[str, Any], *, path: str, texts: Sequence[str] = (), decoded: bool = False, assess: bool = False, calendar_retains: Callable[[], bool | None] | None = None, photos_retain: Callable[[], bool] = lambda: False) -> dict[str, Any]`

Preserve an existing verdict; never infer silence from unreadable input.

A missing calendar check (or its failure) protects a possible meeting.
User discards are never promoted and user restores outrank all rules.
Photos and wake-word markers bypass transcript-only assessment entirely.

### `stamp_terminal_decision(payload: dict[str, Any], *, path: str) -> None`

Explicit keep policy at an admission boundary; normal assessment follows.

## Internal functions

### `_has_wake_word(texts: Sequence[str]) -> bool`
