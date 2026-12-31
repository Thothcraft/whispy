# `utils.conversations.calls_metrics`

<small>`utils/conversations/calls_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/calls_metrics.py)</small>

Content-free V4 comparisons; never user, name, text or conversation labels.

**`COMPARISONS`** = `_counter()`

**`_CHECKS`** = `frozenset(('call_metadata', 'recap_timing', 'recap_pending', 'recap_not_generated', 'recap_no_recordings', 'recap_failed`


## class `CallsRefactorOutcome(StrEnum)`

- **`UNKNOWN`** = `'unknown'`
- **`AGREE`** = `'agree'`
- **`DISAGREE`** = `'disagree'`
- **`ERROR`** = `'error'`

## Functions

### `observe(check: str, outcome: str, *, size: int | None = None) -> None`

## Internal functions

### `_counter() -> Counter`
