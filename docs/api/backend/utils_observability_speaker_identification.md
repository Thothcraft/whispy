# `utils.observability.speaker_identification`

<small>`utils/observability/speaker_identification.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/speaker_identification.py)</small>

Bounded speaker outcomes; user edits are a biased precision proxy, not FAR.

**`SYNC_SPEAKER_DECISIONS`** = `Counter('omi_sync_speaker_decisions_total', 'Batch voice match attempts, including missing evidence.', ['outcome'])`

**`SYNC_SPEAKER_REVIEWS`** = `Counter('omi_sync_speaker_reviewed_segments_total', 'First manual review of a persisted sync embedding label, per segmen`


## Functions

### `record_speaker_review(uid: str, conversation_id: str, before: Sequence[dict[str, Any]], after: Sequence[dict[str, Any]]) -> None`

Call only after commit. Clearing provenance in that write prevents repeats.

Transaction retries emit nothing; HTTP retries see the cleared provenance.
A crash after commit can lose this best-effort observation. No unedited label
is evidence of correctness and historical labels have unknown provenance.
