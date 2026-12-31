# `utils.conversations.empty_capture`

<small>`utils/conversations/empty_capture.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/empty_capture.py)</small>

Expired zero-content capture placeholders are noise only on the read wire.

Unlike an STT-empty receipt, this is not custody or lifecycle authority. A first
buffered frame sets received=True before any audio span commits, and that frame can
still commit at teardown, so a row whose received audio is not closed waits out the
full transcription age bound. A transcription deadline still in the future is live work. Keep the row and all
audio; any late content or active producer releases this presentation rule immediately.

## Functions

### `applies(row: Mapping[str, Any], *, now: datetime | None = None) -> bool`

### `project(row: dict[str, Any], *, now: datetime | None = None) -> dict[str, Any]`
