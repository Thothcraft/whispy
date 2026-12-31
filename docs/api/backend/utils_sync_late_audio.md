# `utils.sync.late_audio`

<small>`utils/sync/late_audio.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/late_audio.py)</small>

Already-transcribed late listen audio uses the ordinary temporal sync intake.

No live target is inferred from the socket carrying a historical batch. The
same assignment index, privacy fences, retries, hold and enrichment outbox as
WAL intake own the recording. Original audio custody remains with listen/WAL.

## Functions

### `ingest_late_transcript(uid: str, row: dict, segments: list[dict]) -> dict`
