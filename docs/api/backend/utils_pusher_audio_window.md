# `utils.pusher_audio_window`

<small>`utils/pusher_audio_window.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/pusher_audio_window.py)</small>

Pure window framing and overlap proof for the pusher capture buffer.

**`AUDIO_TIMELINE_CONTINUITY_TOLERANCE`** = `0.001`


## Functions

### `append_window_run(*, durable: bool, sequence: int, buffer: bytearray, audio_data: bytes, start: float, budget: ByteBudget, gap_before: bool = False) -> tuple[Optional[dict], bool]`

Buffer one accepted private-cloud run; returns (frame checkpoint, stored).

The checkpoint pins the run into the durable window manifest when the
session runs the outbox; legacy sessions buffer the same bytes for the
batched .batch.enc projection without a checkpoint.

### `v2_overlap_conflict(run_start: float, overlap_bytes: int, audio: bytes, *, sample_rate: int, private_cloud_chunk_start_time: float | None, private_cloud_sync_buffer: bytearray, v2_flushed_runs: Deque[Tuple[float, float, str]], frames: list[dict] | None = None) -> bool`

True when the overlapping range's bytes cannot be proven identical.

The overlap region [run_start, run_start + overlap_bytes) is
verified against the live buffer (byte compare) and, for the part
predating it, against the flushed-run digest ledger. Any region
that can be neither compared nor digest-matched is a conflict: the
already-stored bytes stay, the unverified overlap is dropped, and
only the frame's new tail past the accepted end is kept.
