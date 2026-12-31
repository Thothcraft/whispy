# `utils.stt.duration_probe`

<small>`utils/stt/duration_probe.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/duration_probe.py)</small>

Single-request PyAV worker; no account, provider, or ledger access.

## Functions

### `audio_seconds(audio_file: BinaryIO) -> int`

Probe the uploaded media, rather than billing transcript timestamp gaps.

PyAV is the existing FFmpeg binding used by voice-duration accounting.
The existing seekable upload spool supports containers whose metadata is
at the end, without an external ffprobe binary or a resident body copy
while waiting for a provider slot. The child installs a null log callback
before opening media; exception details never enter the response.

### `main() -> None`
