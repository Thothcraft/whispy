# `utils.sync.source_reuse_decode`

<small>`utils/sync/source_reuse_decode.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/source_reuse_decode.py)</small>

CPU-only exact-file proof packing; never imported by source receipt readers.

## Functions

### `decode_for_intake(paths: Sequence[str], max_seconds: float, uid: str, context: Mapping[str, Any] | None, *, decoder: Callable[..., Iterable[AudioUnit]]) -> Generator[AudioUnit, None, None]`

Opt in at the source-reuse caller; leave the shared clock/coverage path intact.

### `eligible(paths: Sequence[str], context: Mapping[str, Any] | None) -> bool`

### `decode_sources(paths: Sequence[str], *, uid: str, context: Mapping[str, Any], decoder: Callable[..., Iterable[AudioUnit]], max_seconds: float, received_at: float | None = None) -> Generator[AudioUnit, None, None]`

Hash original bytes before the destructive WAL decoder; never dedupe PCM alone.
