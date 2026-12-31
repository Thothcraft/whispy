# `database.open_loops`

<small>`database/open_loops.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/open_loops.py)</small>

Firestore open-loop store: per-user loops and daily surfaced cards.

Storage layout:

- ``users/{uid}/open_loops/{loop_id}`` — one document per loop. The whole loop
  dict (quotes from the owner's conversations) is stored as one derived JSON
  blob: zlib-compressed and AES-encrypted for **every** user, the enhanced
  protection shape from ``database/conversations.py`` applied unconditionally
  because the content is conversation-derived regardless of tier. The raw
  document is ``{id, data: <encrypted blob>, data_compressed: True}`` plus a
  plain ``status``/``last_activity_at`` mirror used only for bounded-read
  triage; nothing readable leaves the blob.
- ``users/{uid}/open_loop_cards/{date}`` — the per-local-day surfaced cards
  (state pending|done|remind|dropped). Its existence is also the daily pass's
  once-per-day marker; an empty cards list still marks the pass as run.
- ``users/{uid}/open_loop_claims/{date}`` — the spend guard: a tiny plain
  document claimed atomically (create-if-absent) **before** the pass's model
  call, so retried recap ticks, abandoned workers and the locked-retry path
  can never double-pay for one local day. ``state`` is ``claimed``/``ran``/
  ``failed``; ``attempts`` bounds a genuinely failed day to one retry.

The collection is read by streaming the subcollection and filtering in code
(no queries, no new indexes); expiry plus the store cap keep it small.

**`OPEN_LOOPS_COLLECTION`** = `'open_loops'`

**`OPEN_LOOP_CARDS_COLLECTION`** = `'open_loop_cards'`

**`OPEN_LOOP_CLAIMS_COLLECTION`** = `'open_loop_claims'`

**`CARD_STATE_PENDING`** = `'pending'`

**`DATA_FIELD`** = `'data'`

**`DATA_COMPRESSED_FIELD`** = `'data_compressed'`

**`CLAIM_STATE_CLAIMED`** = `'claimed'`

**`CLAIM_STATE_RAN`** = `'ran'`

**`CLAIM_STATE_FAILED`** = `'failed'`

**`CLAIM_STALE_SECONDS`** = `600`

**`MAX_PASS_ATTEMPTS`** = `2`


## Functions

### `upsert_loop(uid: str, loop: Dict[str, Any], *, firestore_client: Any = None) -> None`

Write one loop document (full overwrite; loops are small and self-contained).

### `delete_loops(uid: str, loop_ids: List[str], *, firestore_client: Any = None) -> None`

### `get_loops(uid: str, *, firestore_client: Any = None) -> List[Dict[str, Any]]`

All stored loops, decoded. Undecodable documents are skipped, not fatal.

### `get_cards_doc(uid: str, date_str: str, *, firestore_client: Any = None) -> Optional[Dict[str, Any]]`

The raw cards document for one local day, or None when the pass has not run.

### `get_cards(uid: str, date_str: str, *, firestore_client: Any = None) -> Optional[List[Dict[str, Any]]]`

The decoded cards for one local day; None when the pass has not run.

### `set_cards(uid: str, date_str: str, cards: List[Dict[str, Any]], *, firestore_client: Any = None) -> None`

Store the day's surfaced cards (possibly empty) — also the pass-ran marker.

### `cards_doc_ref(uid: str, date_str: str, *, firestore_client: Any = None)`

### `transition_card_state(uid: str, date_str: str, card_id: str, state: str, answered_at: Optional[str], *, from_state: str = CARD_STATE_PENDING, firestore_client: Any = None) -> Optional[Dict[str, Any]]`

Move one card of the day's document from ``from_state`` (pending) to ``state`` atomically.

On contention (another answer committed since this transaction's read) the
Firestore wrapper re-runs the body against the committed state, so the
check-then-update can never overwrite a concurrent answer with a stale
snapshot of the document.

### `claim_daily_pass(uid: str, date_str: str, *, now: Optional[datetime] = None, firestore_client: Any = None) -> bool`

Atomically claim this user's pass for this local day, before the model call.

``create()`` is Firestore's compare-and-insert: exactly one of N concurrent
callers wins the fresh claim, everyone else sees the existing claim and
skips — the double-spend guard for retried ticks, abandoned workers and
the recap's locked-retry path. A ``failed`` (or long-``claimed``) day may
be re-claimed once, bounded by ``MAX_PASS_ATTEMPTS``; the retry path runs
on a later 15-minute tick, never concurrently with a live claim.

### `mark_daily_pass_ran(uid: str, date_str: str, *, firestore_client: Any = None) -> None`

Settle the claim after the day's cards are stored (best-effort).

### `mark_daily_pass_failed(uid: str, date_str: str, *, firestore_client: Any = None) -> None`

Release a failed claim so the day may retry once (best-effort).

## Internal functions

### `_json_default(value: Any) -> str`

### `_protect(value: Any, uid: str) -> str`

### `_reveal(raw: Any, uid: str) -> Any`

### `_collection(uid: str, name: str, firestore_client: Any)`

### `_loop_ref(uid: str, loop_id: str, *, firestore_client: Any = None)`

### `_transition_card(transaction: Any, uid: str, ref: Any, date_str: str, card_id: str, state: str, answered_at: Optional[str], from_state: str = CARD_STATE_PENDING) -> Optional[Dict[str, Any]]`

`@firestore.transactional`

Read-check-update of one card's state, serialized against every other answer.

The whole cards document is one encrypted blob, so a field-level update of a
single card is not possible; the transaction is what keeps two in-flight
answers from each resurrecting the other's card as pending. Returns the
answered card, or None when the day has no document, the card is missing or
it is no longer pending (answered elsewhere — the caller's 409).

### `_claim_ref(uid: str, date_str: str, firestore_client: Any)`

### `_parse_claim_moment(value: Any) -> Optional[datetime]`
