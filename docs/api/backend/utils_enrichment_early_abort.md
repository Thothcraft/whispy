# `utils.enrichment.early_abort`

<small>`utils/enrichment/early_abort.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/enrichment/early_abort.py)</small>

Stop an enrichment reprocess run before its LLM work once a newer sync revision owns the conversation.

The enrichment consumer marks its delivery (``ACTIVE``); ``process_conversation`` builds the checkpoint from
the conversation it was handed, so the frozen legacy sync callback and every other caller are unchanged.
A run is fenced only while its row is live: a deleted or redirected row continues so the existing redirect
handling (``before_notes`` -> ``ConversationAbsorbed`` -> custody transfer) keeps the outbox obligation.

**`_FIELDS`** = `['sync_content_revision', 'deleted', 'sync_merged_into']`


## Functions

### `checkpoint_for(uid: str, conversation: Any) -> Callable[[str], None] | None`

A revision checkpoint for this enrichment delivery, or None when none applies.
