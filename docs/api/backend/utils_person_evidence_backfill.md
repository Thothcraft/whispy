# `utils.person_evidence_backfill`

<small>`utils/person_evidence_backfill.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/person_evidence_backfill.py)</small>

Seed ``people/{id}.label_evidence`` from existing manual-assignment receipts.

Receipts do not record whether a decision came from the transcript tag sheet or a
suggestion card, so every receipt conversation counts as one hand label. Counting is
keyed per conversation (``manual_labels:<conversation_id>``), so re-running, resuming,
or overlapping with live labels never counts a conversation twice.

## Functions

### `receipt_conversations_by_person(conversations: Iterable[Tuple[str, Mapping[str, Any]]], decode: DecodeReceipt) -> Dict[str, List[str]]`

person_id -> conversation ids whose receipt names them. Skips deleted and merged-away rows.

### `backfill_person(client: Any, uid: str, person_id: str, conversation_ids: List[str], now: datetime, *, apply: bool) -> Optional[Dict[str, Any]]`

Merge one person's receipt conversations into their tally. Returns the new tally, or None when unchanged.
