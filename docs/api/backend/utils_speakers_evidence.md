# `utils.speakers.evidence`

<small>`utils/speakers/evidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speakers/evidence.py)</small>

Build ranked conversation evidence and project labels through the manual receipt.

Only this producer decides which acoustic candidates may label a segment. Roster
names remain low-prior hypotheses, including when there is exactly one attendee.

**`_COHORT_ENV`** = `dict(mode='SPEAKER_EVIDENCE_MODE', percent='SPEAKER_EVIDENCE_MODE_SERVE_PERCENT', digests='SPEAKER_EVIDENCE_MODE_SERVE_U`

**`FLAG`** = `_COHORT_ENV['mode']`

**`MAX_VOICE_CANDIDATES`** = `16`

**`MAX_ROSTER_CANDIDATES`** = `32`

**`MAX_SIMILARITIES`** = `256`


## Functions

### `get_evidence(uid: str, conversation_id: str) -> SpeakerEvidence | None`

### `roster_candidates(context: Any) -> list[dict]`

Only explicit attendee names; never infer an identity from a meeting title.

### `cluster_key(segment: Any, resolution: Any, channel_ids: set[str]) -> tuple`

The producer and count observer share the same voice/channel partition.

### `build_evidence(segments: Sequence[Any], resolution: Any = None, *, receipt: Mapping | None = None, roster: Sequence[Mapping] = (), abstentions: Sequence[str] = (), channel_ids: Sequence[str] = (), energies: Mapping[str, float] | None = None, near_field_allowed: bool = False) -> SpeakerEvidence`

### `project_labels(evidence: SpeakerEvidence, receipt: Mapping) -> dict[str, tuple[bool, str | None]]`

Joint acoustic decisions, then the same generation/scoping rules as storage.

## Internal functions

### `_get(value: Any, key: str, default: Any = None) -> Any`

### `_person(person_id: str) -> str`

### `_receipt_scope(segment: Any, scope: str | None) -> str | None`

A retained provider scope keeps carried receipts valid after resolution.

### `_manual_decision(current: Mapping, origin: Mapping, receipt: Mapping, rejected: dict) -> dict | None`
