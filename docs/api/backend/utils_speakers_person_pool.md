# `utils.speakers.person_pool`

<small>`utils/speakers/person_pool.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speakers/person_pool.py)</small>

Reversible person voiceprint contributions. Pure; publication fences live in DB.

**`MAX_CONTRIBUTIONS`** = `5`

**`POOL_KEY`** = `'person_voice_confirmations'`

**`BASE_KEY`** = `'person_voice_base'`

**`QUALITY`** = `Counter('omi_speaker_evidence_person_sample_total', 'Pooled person sample quality', ['outcome'])`


## class `PersonVoiceQualityError(ValueError)`

## Functions

### `reject(reason: str) -> NoReturn`

### `shadow_profile(uid, person, profile)`

Compare without changing the legacy transaction or its sample cleanup.

### `pool_profile(person: Mapping, profile: Mapping) -> tuple[dict, list[str]]`

One contribution per conversation; duplicates replace rather than amplify it.

### `retract_profile(person: Mapping, conversation_ids: Sequence[str], segment_ids: Sequence[str]) -> tuple[dict, list[str]]`

Undo only intersecting contributions, also after the serving flag is rolled back.

### `remove_sample(person: Mapping, sample_path: str) -> dict`

Audio deletion retracts its vector too, even when other samples remain.

## Internal functions

### `_materialize(base: Mapping, entries: Sequence[Mapping]) -> dict[str, Any]`
