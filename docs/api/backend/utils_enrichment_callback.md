# `utils.enrichment.callback`

<small>`utils/enrichment/callback.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/enrichment/callback.py)</small>

Enrichment callback: re-run conversation processing after new segments land (plan C2).

Extracted verbatim from ``utils/sync/pipeline.py:_reprocess_conversation_after_update`` so the
``sr-`` outbox no longer imports legacy transcription. The legacy copy stays for the non-coalescing
direct path until pipeline.py is unfrozen (#21932/#20662) or deleted (C11);
``tests/unit/test_enrichment_callback_parity.py`` keeps the two bodies identical until then.

**`_LINEAGE_RETRY_LANGUAGE`** = `'__stored_conversation_language__'`


## Functions

### `enrich_conversation(uid: str, conversation_id: str, language: str, *, user_selected: bool = False)`

`@observe_sync_failures`

Reassess relevance and regenerate notes after sync appends.
