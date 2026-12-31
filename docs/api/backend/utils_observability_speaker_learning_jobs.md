# `utils.observability.speaker_learning_jobs`

<small>`utils/observability/speaker_learning_jobs.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/speaker_learning_jobs.py)</small>

Privacy-safe instrumentation for durable speaker-learning jobs.

One counter, closed enums only: target (owner/person) and outcome (queued,
retried, stored, plus each terminal reason). Never names, transcript text,
audio, embeddings, or ids.

**`SPEAKER_LEARNING_JOBS`** = `_speaker_learning_jobs_counter()`

**`_TARGETS`** = `frozenset({'person', 'owner'})`

**`_OUTCOMES`** = `frozenset({'queued', 'retried', 'stored', 'exhausted', 'superseded', 'deleted', 'locked', 'discarded', 'disabled', 'capa`


## Functions

### `record_speaker_learning_job_events(events) -> None`

## Internal functions

### `_speaker_learning_jobs_counter() -> Counter`
