# `utils.conversations.finalization_failure`

<small>`utils/conversations/finalization_failure.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/finalization_failure.py)</small>

Pure classification of a failed earlier-conversation finalization in a listen session.

No IO: string and type checks over the exception only. The Firestore message
names the rejected document by its uid-bearing path, so callers log only the
bounded tokens returned here, never the message.

## class `FinalizationFailure`

Decorators: `dataclass(frozen=True)`

- **`reason`** = `str`
- **`document`** = `str`
- **`names_conversation`** = `bool`

### `conversation_at_size_limit(self) -> bool`

`@property`

## Functions

### `classify_finalization_failure(error: BaseException, conversation_id: str) -> FinalizationFailure`
