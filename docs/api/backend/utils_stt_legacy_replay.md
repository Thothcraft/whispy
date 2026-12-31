# `utils.stt.legacy_replay`

<small>`utils/stt/legacy_replay.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/legacy_replay.py)</small>

Pinned pre-recovery replay/failover helpers (STT_FAILOVER_RECOVERY_ENABLED off).

These helpers preserve the legacy cross-provider replay path.

## Functions

### `async retry_failed_replacement(receiver: Any, raw: Any, epoch: Any, hop: Any, previous: Any) -> bool`

Walk past a late rejection without discarding its un-emitted replay.

### `replay_chunks(socket: Any, chunks: tuple[tuple[int, bytes], ...], *, source: ResilientAudio | None, provider: str) -> int | None`

Return the first rejected sample, or None when the snapshot was accepted.
