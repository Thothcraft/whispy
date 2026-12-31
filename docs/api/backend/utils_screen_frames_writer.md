# `utils.screen_frames.writer`

<small>`utils/screen_frames/writer.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/screen_frames/writer.py)</small>

The writer boundary (contract §5).

This module is the ONLY code path in the codebase allowed to write
BUCKET_SCREEN_FRAMES. It:

1. Verifies the approval (signature, structure, expiry) via `approval.verify_approval`.
2. Re-derives the digest over the exact bytes handed to it and checks it against
   the approval's claimed canonical_sha256 — the approval binds to specific
   bytes, not to "a frame that was approved at some point."
3. Atomically consumes the approval's jti (Redis SETNX with TTL) BEFORE writing,
   so a replayed approval can never write twice.
4. Only then calls the storage layer to write the bucket.

DEPLOY PREREQUISITE (contract §5): this function must run under a separate
service account with write access to BUCKET_SCREEN_FRAMES only, granted only
to the writer's execution identity. This module cannot provision that IAM
split — it is infrastructure that must exist before this code is trusted
with real traffic, not something a PR can create.

## class `ScreenFrameWriteError(Exception)`

The approval could not be used to write anything.

Every raise site here happens strictly before any bytes reach GCS,
except upload_failed (raised only after the jti is already consumed —
burning a jti on a failed upload is safe: it just makes that specific
approval unusable, which is the fail-closed direction).

## class `WrittenScreenFrame`

Decorators: `dataclass(frozen=True)`

- **`frame_id`** = `str`
- **`uid`** = `str`
- **`conversation_id`** = `str`
- **`storage_bucket`** = `Optional[str]`

## Functions

### `write_screen_frame(approval_token: str, *, jpeg_bytes: bytes, thumbnail_jpeg_bytes: bytes) -> WrittenScreenFrame`

Verify, then write. Raises ScreenFrameWriteError and writes nothing on
any failure: expired/malformed/tampered approval, wrong-digest bytes, or a
replayed jti.
