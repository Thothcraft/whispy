# `utils.speakers.processing`

<small>`utils/speakers/processing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speakers/processing.py)</small>

Finalize adapter: record evidence once, compare in shadow, project in cohort.

**`TOTAL`** = `Counter('omi_speaker_evidence_total', 'Speaker evidence production outcomes', ['status', 'outcome'])`

**`AGREEMENT`** = `Counter('omi_speaker_evidence_shadow_agreement_total', 'Label projection comparison', ['outcome'])`

**`OWNER_SHARE`** = `Counter('omi_speaker_evidence_confident_owner_total', 'Conversations with a confident owner', ['present'])`

**`ANCHORS`** = `Counter('omi_speaker_evidence_owner_anchor_total', 'Owner anchor method', ['anchor'])`

**`COUNT_HINTS`** = `Counter('omi_speaker_evidence_count_hint_total', 'Participant count refinement', ['outcome'])`

**`SHADOW_SAMPLE_PERCENT`** = `5.0`


## class `EvidencePass`

Decorators: `dataclass`

- **`resolution`** = `Any`
- **`reason`** = `str`
- **`abstentions`** = `set[str]`
- **`energies`** = `dict[str, float]`
- **`channel_ids`** = `list[str]`

## Functions

### `begin(conversation = None)`

### `capture_energy(segment_id, pcm)`

### `energy_metadata()`

### `restore_energy(values)`

### `reason(value: str) -> None`

### `capture_resolution(resolution: Any) -> None`

### `window_abstentions(placements, abstained)`

### `finish(token, uid: str, conversation: Any, receipt: Any) -> None`

## Internal functions

### `_roster(uid: str, conversation: Any) -> list[dict]`
