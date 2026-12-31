# `utils.speakers.context`

<small>`utils/speakers/context.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speakers/context.py)</small>

Context supplies hypotheses and counts, never name-only identity labels.

**`NAME_LINKS`** = `Counter('omi_speaker_evidence_name_link_total', 'Uncorroborated name links', ['outcome'])`


## Functions

### `name_only_allowed(uid: str) -> bool`

Gate shared by sync and the live introduction hook; no identity guessing.

### `unique_roster(roster: Sequence[Mapping]) -> list[dict]`

### `participant_hint(roster: Sequence[Mapping], segments: Sequence) -> int | None`
