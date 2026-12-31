# `utils.conversations.factory`

<small>`utils/conversations/factory.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/factory.py)</small>

## Functions

### `deserialize_conversation(data: Union[Conversation, Mapping[str, Any]]) -> Conversation`

Convert a raw dict (e.g. from Firestore) into a Conversation object.

If already a Conversation instance, returns it unchanged.
Construction goes through Conversation(**data) so __init__ side-effects
(plugins_results sync, processing_memory_id sync) are preserved.

### `deserialize_conversations(items: Sequence[Union[Conversation, Mapping[str, Any]]], on_error: Optional[Callable[[Union[Conversation, Mapping[str, Any]], Exception], None]] = None) -> List[Conversation]`

Batch-deserialize a sequence of dicts or Conversation objects.

Skips any malformed records that fail validation, logging a warning,
so that one corrupted or legacy document cannot break batch operations
(such as RAG retrieval, Wrapped year-in-review, and developer queries).
Mirrors Person.deserialize_many_safe and Message.deserialize_many_safe.
