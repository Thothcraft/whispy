# `utils.observability.routing_cohort`

<small>`utils/observability/routing_cohort.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/routing_cohort.py)</small>

Bounded intent-to-treat telemetry for managed live-STT sockets.

Companion series preserve existing metric schemas. No UID, endpoint, target or
session identifier is retained. Context follows child tasks; adapters and
attempts also pin the object so later callbacks cannot borrow another socket.

**`COHORT_OUTCOMES`** = `Counter('omi_stt_routing_cohort_outcomes_total', 'Managed router cohort terminal attempts and completed-session outcomes`

**`COHORT_PAID_AUDIO`** = `Counter('omi_stt_routing_cohort_paid_audio_seconds_total', 'Paid adapter accepted PCM seconds including replay, emitted `

**`COHORT_WINDOW_FIRST_TEXT`** = `Histogram('omi_stt_routing_cohort_window_first_text_seconds', 'Parakeet-window first VAD speech to first emitted text, b`

**`_SIGNALS`** = `{'terminal': ('success', 'failure', 'cancelled'), 'transcript': ('transcribed', 'no_transcript', 'too_short'), 'fallback`

**`_PAID`** = `('soniox', 'modulate', 'deepgram')`


## class `RoutingCohort`

### `__init__(self, arm: str)`

### `window_first_text(self, seconds: float) -> None`

Companion to the existing window histogram; one observation per emitting leg.

### `terminal(self, outcome: str) -> None`

### `paid_audio(self, provider: str, seconds: float) -> None`

### `finish(self, transcript: str, *, terminal_after_text: bool) -> None`
