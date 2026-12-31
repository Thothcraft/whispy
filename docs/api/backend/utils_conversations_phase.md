# `utils.conversations.phase`

<small>`utils/conversations/phase.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/phase.py)</small>

Read-only compatibility projection of legacy lifecycle facts; no clocks, IO or writes.

## class `ConversationPhase(str, Enum)`

- **`CAPTURING`** = `'capturing'`
- **`SEALED`** = `'sealed'`
- **`PROCESSING`** = `'processing'`
- **`TRANSCRIBED`** = `'transcribed'`
- **`COMPLETE`** = `'complete'`
- **`SETTLED`** = `'settled'`
- **`DISCARDED`** = `'discarded'`
- **`QUARANTINED`** = `'quarantined'`
- **`DEAD_LETTER`** = `'dead_letter'`
- **`FAILED`** = `'failed'`
- **`MERGED`** = `'merged'`

## class `EpisodePhase(str, Enum)`

- **`LIVE`** = `'live'`
- **`CLOSING`** = `'closing'`
- **`CLOSED`** = `'closed'`
- **`COMPOSED`** = `'composed'`
- **`REDIRECTED`** = `'redirected'`

## Functions

### `derive_episode_phase(doc: Mapping[str, Any] | None) -> EpisodePhase`

Precedence: redirect > live (closing if wrap-up requested) > closed/composed.

Explicit ``status=live`` outranks stale closed/composed timestamps after a reopen.
A closed episode with a fingerprint is composed unless regeneration is requested.
Missing/unknown status defaults to live; closed_at alone supports legacy closed rows.
Composition freshness (notes hash, version, member changes, backoff) remains the
composer's job: this projection makes no reads and cannot verify those facts.

### `derive_conversation_phase(doc: Mapping[str, Any] | None, episode: Mapping[str, Any] | None = None) -> ConversationPhase`

Derive only from stored facts, in this precedence order (first match wins).

1. Deleted/redirected donors -> merged (there is no separate deleted phase).
2. Stored/effective relevance discard -> discarded; explicit curation protects
   an old relevance receipt, but never overrides the stored discarded flag.
3. Dead-letter > failed status/upload failure. Quarantined is reserved: its
   only stored evidence lives on batch receipts, absent from conversation docs.
4. Batch custody without a durable projection: processing if status says so;
   otherwise sealed if audio is closed with no producers/partial tail, capturing
   otherwise. Provisional live transcript/summary and queued finalization do
   not prove batch delivery. Lane ownership alone never proves admission.
5. Delivered/waived summary (including local-only completion) -> complete,
   or settled for standalone rows / an already supplied composed episode.
6. Durable transcript/projection -> transcribed; processing/job ownership ->
   processing; closed audio -> sealed; missing/unknown fields -> capturing.

Completed alone is insufficient evidence of summary delivery. Below-floor
server minima intentionally waive summary debt and remain complete/settled.
No phase field is consulted: this stays an independent shadow of legacy facts.
No fetching an episode, decoding encrypted text, threshold/flag reads or clocks.

## Internal functions

### `_mapping(value: Any) -> Mapping[str, Any]`

### `_text(value: Any) -> str`
