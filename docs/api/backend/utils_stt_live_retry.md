# `utils.stt.live_retry`

<small>`utils/stt/live_retry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/live_retry.py)</small>

One fast, jittered same-target retry after a connection-level failure.

A transient transport drop (connect timeout, connection_lost/send_failed
before the first text) on a provider that is not benched is retried once on
the same target before the chain falls through. Without it, a Soniox connect
blip with no permitted successor exhausted the session, or fell to a last
resort failing at 40% (prod 2026-10-20). Typed provider rejections (4xx/5xx,
429, budget, auth, capacity) never retry here; they have their own paths.

**`SAME_TARGET_RETRY_REASONS`** = `frozenset({'connection_lost', 'timeout', 'send_failed'})`

**`SAME_TARGET_RETRY_FAMILIES`** = `frozenset({'soniox', 'modulate', 'deepgram'})`

**`RETRY_JITTER_SECONDS`** = `(0.1, 0.5)`


## Functions

### `same_target_retry_allowed(reason: str | None, *, text_seen: bool | None, stage: int, circuit_open: bool, already_retried: bool, family: str = 'soniox') -> bool`

Pure policy: one retry, connection-level, before text, not benched.

### `retry_jitter_seconds(rng: random.Random | None = None) -> float`
