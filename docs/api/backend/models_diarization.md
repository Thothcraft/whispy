# `models.diarization`

<small>`models/diarization.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/diarization.py)</small>

Provider-independent turn contract; seconds share the submitted PCM clock.

**`OMI_EMBEDDING_SPACE`** = `'pyannote/wespeaker-voxceleb-resnet34-LM:v2'`


## class `SpeakerTurn(BaseModel)`

- **`start`** = `float`
- **`end`** = `float`
- **`speaker`** = `str`

## class `OverlapRegion(BaseModel)`

- **`start`** = `float`
- **`end`** = `float`
- **`speakers`** = `list[str]`

## class `SpeakerCentroid(BaseModel)`

- **`embedding`** = `list[float]`
- **`evidence_seconds`** = `float`

## class `DiarizationResult(BaseModel)`

- **`turns`** = `list[SpeakerTurn]`
- **`overlaps`** = `list[OverlapRegion]`
- **`centroids`** = `dict[str, SpeakerCentroid]`
- **`embedding_space`** = `str`
- **`version`** = `str`
- **`provenance`** = `dict[str, str]`
- **`audio_seconds`** = `float | None`
- **`inference_seconds`** = `float | None`

### `validate_clock(self)`

`@model_validator(mode='after')`
