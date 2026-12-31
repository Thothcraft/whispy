# `utils.capture.coverage_alignment`

<small>`utils/capture/coverage_alignment.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/capture/coverage_alignment.py)</small>

Bounded cross-device speech alignment. Wall time proposes; text proves.

The existing shared-speech matcher supplies independent sentence support. A
stricter ordered alignment then proves each secondary line is retained in the
primary before the entire secondary can disappear from the event list. Labels
and speaker identities never participate. No text is returned or persisted.

**`VERSION`** = `'cross_device_v1'`

**`MAX_LINES`** = `512`

**`MAX_CHARS`** = `131072`

**`MAX_ALIGNMENT_WORK`** = `262144`

**`_WORD`** = `re.compile('[^\\W_]+', re.UNICODE)`


## class `Alignment`

Decorators: `dataclass(frozen=True)`

- **`primary_id`** = `str | None`
- **`secondary_id`** = `str | None`
- **`would_fold`** = `bool`
- **`reason`** = `str`
- **`duplicate_lines`** = `int`
- **`secondary_lines`** = `int`

### `duplicate_line_rate(self) -> float`

`@property`

### `evidence(self) -> dict`

## Functions

### `device(row: Mapping[str, Any]) -> str | None`

### `distinct_streams(first: Mapping[str, Any], second: Mapping[str, Any]) -> bool`

### `quality_rank(row: Mapping[str, Any]) -> tuple`

Pendant first, then SNR, word confidence, duration and stable identity.

Missing quality stays below measured quality; no speaker confidence is used.
Only server-retained acoustic metadata is read, never a user identity label.

### `policy_metadata(row: Mapping[str, Any]) -> dict`

Metadata that must remain stable between alignment and commit.

### `align(first: Mapping[str, Any], second: Mapping[str, Any]) -> Alignment`

## Internal functions

### `_number(value: Any) -> TypeGuard[int | float]`

### `_words(text: str) -> tuple[str, ...]`

### `_lines(row: Mapping[str, Any]) -> list[tuple[float, float, tuple[str, ...]]] | None`
