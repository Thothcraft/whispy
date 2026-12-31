# `database.action_item_dedup`

<small>`database/action_item_dedup.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/action_item_dedup.py)</small>

Read-only, bounded proof that conversation task dedup has no candidates.

## Functions

### `may_have_recent_dedup_candidates(uid: str, cutoff: datetime, excluded_conversation_ids: set[str], *, firestore_client: Any = None) -> bool`

Prove an empty dedup pool with at most 16 projected document reads.

Use the existing single-field timestamp indexes, not completed=False:
legacy rows can omit completed and updated_at. An ordered cursor (rather
than a type-restricted inequality filter) also includes strings, which
Firestore sorts after timestamps. Legacy ISO dates pass through the same
read codec as get_action_items_by_ids.

A full page is inconclusive: keep Pinecone rather than scan more rows or
incorrectly hide an eligible item beyond the page. No shared cache or
writes are involved; exclusions belong to this processing invocation.
