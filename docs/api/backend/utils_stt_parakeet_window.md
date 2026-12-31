# `utils.stt.parakeet_window`

<small>`utils/stt/parakeet_window.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/parakeet_window.py)</small>

Bounded, speech-only live TDT over the healthy batch endpoint.

**`WINDOW_AGC_TARGET_PEAK`** = `0.8`

**`WINDOW_AGC_MAX_GAIN`** = `4.0`

**`WINDOW_INGEST_AGC`** = `True`

**`WINDOW_AGC_DEADBAND_PEAK`** = `0.4`

**`WINDOW_AGC_TAIL_SECONDS`** = `10.0`

**`_INT16_ABS_MAX`** = `32767.0`

**`HEAD_RECOVERY_MIN_GAP_SECONDS`** = `3.0`

**`HEAD_RECOVERY_MIN_SPEECH_SECONDS`** = `2.0`

**`EMPTY_CAP_SLIDE_SECONDS`** = `6.0`

**`STRANDED_SILENCE_SECONDS`** = `5.0`

**`ANSWERED_CONTEXT_RETENTION_SECONDS`** = `90.0`

**`FIRST_TEXT_DEADLINE_SECONDS`** = `12.0`

**`FIRST_POST_SECONDS`** = `8.0`

**`DEADLINE_CUT_POST_LATENCY_SECONDS`** = `1.2`

**`SHORT_SPEECH_EPISODE_SECONDS`** = `1.0`

**`ANSWERED_EMPTY_SPEECH_BUDGET_SECONDS`** = `3.0`

**`MAX_EMPTY_STREAK`** = `4`


## class `SessionPcmGain`

Causal bounded peak AGC. Fast attack, no release, never attenuates.

The first chunk uses its own peak (maximum immediate boost, up to the cap).
Later chunks use the session running-max of *pre-gain* peaks. There is no
warm-up and no initial peak guess: both would under-gain the opening
utterance, which is when this decoder is most start-sensitive.

### `__init__(self) -> None`

### `apply(self, pcm: bytes) -> bytes`

## class `_WindowJob` *(internal)*

Decorators: `dataclass(frozen=True)`

- **`pcm`** = `bytes`
- **`start`** = `float`
- **`duration`** = `float`
- **`start_bytes`** = `int`
- **`end_bytes`** = `int`
- **`force`** = `bool`
- **`pause`** = `bool`
- **`stranded_flush`** = `bool`

## class `WindowAdmission`

Process admission; no await between checking and acquiring a slot.

### `__init__(self) -> None`

### `available(self) -> bool`

### `acquire(self) -> Callable[[], None]`

## class `WindowedParakeetSocket(ParakeetStreamingSocket)`

One in-flight POST, sentence-anchored windows, bounded replica recovery.

The owner must supply only actively VAD-gated audio. A gate fault kills the
socket before any raw audio reaches send(). All shutdown paths release admission.
Pressure and admission caps own local capacity; buffer overflow fails the leg.

### `__init__(self, callback: Callable[[list[dict[str, Any]]], None], api_url: str, sample_rate: int, release: Callable[[], None], *, qualification_diarization: bool = False) -> None`

### `set_health_callbacks(self, on_success: Callable[[], None], on_close: Callable[[], None]) -> None`

### `typed_death_reason(self) -> str | None`

`@property`

### `capacity_subtype(self) -> str | None`

`@property`

### `has_untranscribed_speech(self) -> bool`

Whether replay still protects speech that this leg has not emitted.

### `replay_anchor_sample(self) -> int | None`

Provider sample before which emitted text makes capture replay unnecessary.

### `set_replay_progress_callback(self, callback: Callable[[], None]) -> None`

### `replay_diagnostics(self, capture_seconds: float, admitted_seconds: float) -> ReplayLagDiagnostics`

Snapshot state before fail() cancels a POST or pacing wait.

### `request_replay_cut(self) -> None`

Bound capture-ring lag on the next TDT result that contains text.

### `start(self) -> None`

### `replay_accounted_span(self) -> tuple[int, int] | None`

Answered-empty audio remains eligible for replay until capture ages it out.

### `replay_pending_sample(self) -> int | None`

Separate unresolved speech capacity from retained answered-empty history.

### `observe_capture(self, is_speech: bool, duration: float) -> None`

Only a long capture silence may resolve a stranded fragment.

### `mark_speech(self) -> None`

### `send(self, data: bytes) -> bool`

### `observe_session_peak(self, peak: float) -> None`

Fold a pre-VAD incoming peak into the posted envelope.

LiveLegSocket observes every chunk, including those the gate later
drops. Posted AGC must use that same running-max so VAD and TDT share
one session envelope. Does not mark the buffer as gained.

### `finalize(self, *, vad_pause: bool = False) -> None`

### `fail(self, reason: str, *, capacity_subtype: str | None = None) -> None`

### `finish(self) -> None`

### `async drain_and_close(self) -> None`

**Internal methods**

### `_on_pump_done(self, task: asyncio.Task[None]) -> None`

### `_close_health(self) -> None`

### `_record_session_outcome(self) -> None`

### `_cancel_first_text_timer(self) -> None`

### `_expire_first_text(self) -> None`

### `_has_unanswered_speech(self) -> bool`

### `_buffer_cap(self) -> int`

### `_compact_speech_spans(self) -> None`

Keep VAD flicker bounded without forgetting speech or the POST anchor.

### `_observe_agc_peak(self, data: bytes) -> None`

### `_normalize_posted_pcm(self, pcm: bytes) -> bytes`

### `_ordinary_speech_locked(self) -> bool`

### `_shed_capacity(self) -> None`

### `_record_family_failure(self, error_class: str) -> None`

### `async _pump(self) -> None`

### `async _run_job(self, job: _WindowJob) -> None`

### `async _recover_skipped_head(self, job: _WindowJob, segments: list[RawSegment]) -> list[RawSegment]`

### `_speech_bytes_locked(self, start: int, end: int) -> int`

### `_idle_wait_timeout(self) -> float | None`

### `_has_unemitted_speech(self) -> bool`

### `_next_job(self) -> _WindowJob | None`

### `_origin_bytes(self) -> int`

### `_to_seconds(self, n_bytes: int) -> float`

### `_to_bytes(self, seconds: float) -> int`

### `_pcm_range_locked(self, start: int, end: int) -> bytes`

### `_last_speech_end_locked(self, start: int, end: int) -> int | None`

### `_trim_leading_nonspeech_locked(self) -> None`

### `_trim_idle_nonspeech(self) -> None`

### `_advance_anchor(self, new_anchor: int) -> None`

### `async _assign_speaker(self, seg_pcm: bytes) -> int`

### `async _post_window(self, pcm: bytes, *, url: str | None = None, timeout_seconds: float | None = None, attempt: replica_http.PostAttempt | None = None) -> httpx.Response`

### `async _post_replicas(self, pcm: bytes, dur: float) -> list[RawSegment]`

Two distinct pods share the original POST/first-text budget.
One retry per empty episode preserves anchors; silence is not outage.

### `async _post_and_parse(self, pcm: bytes, dur: float) -> list[RawSegment]`

### `_without_loops(segment: RawSegment) -> RawSegment`

`@staticmethod`

### `async _materialize(self, segments: tuple[RawSegment, ...] | list[RawSegment], pcm: bytes, start: float, dur: float) -> tuple[list[dict[str, Any]], bool]`

Convert window-relative TDT segments to stream positions, honestly.

Every emitted position is ``start + rel``: an endpoint never moves to
satisfy monotonicity or the window bounds. TDT timestamps that fall at
or beyond the posted window duration cannot be located in the posted
audio at all (timestamp drift on re-posted windows), and a returned
segment whose interval ends at or before the last emission is a
re-detection of already-emitted audio; both are dropped and counted
instead of being collapsed onto the window/anchor edge as a
zero-length segment (dev 2026-09-26 v2 collapse).

Returns the emitted segments plus whether any segment was dropped for
timestamps at/beyond the window duration, so the caller can refuse to
consume audio whose only text was dropped that way.

### `async _transcribe_chunk(self, pcm: bytes, start: float, dur: float) -> list[dict[str, Any]]`

## Functions

### `stranded_drift_settle_enabled() -> bool`

Kill switch, default on: settle stranded answers whose text was unplaceable.

### `pcm16_peak(pcm: bytes) -> float`

### `bounded_agc_pcm16(pcm: bytes, *, peak: float | None = None, target: float | None = None, max_gain: float | None = None) -> tuple[bytes, float]`

Boost PCM16 toward WINDOW_AGC_TARGET_PEAK of full scale, at most WINDOW_AGC_MAX_GAIN.

Never attenuates. Digital silence (peak 0) is unchanged. `peak` is the session
envelope; when omitted or not yet observed, this buffer's own peak is used.

### `window_needs_gain(peak: float) -> bool`

Whether the POSTED (decode) stage should gain a window with this peak.

Judged per posted window, never on the session envelope: a loud session still
contains quiet passages, and those need the boost. Admission does not consult
this at all — the copy Silero scores is always gained, which is what admits
quiet far-field.

### `posted_window_gain(pcm: bytes, tail_bytes: int) -> float`

One uniform gain for a posted window: chosen by its tail, bounded by its whole.

The tail is the newest audio, which is what this POST exists to transcribe, so it
decides whether the window is quiet and how much boost it wants. The whole window
then caps that boost at the point where it would clip, so rescuing a quiet passage
never distorts a louder prefix. Returns 1.0 to mean "post untouched".

### `connect_window(callback: Callable[[list[dict[str, Any]]], None], sample_rate: int, *, language: str = '') -> WindowedParakeetSocket`

## Internal functions

### `_positive_float_env(name: str, default: float) -> float`

### `_positive_int_env(name: str, default: int) -> int`
