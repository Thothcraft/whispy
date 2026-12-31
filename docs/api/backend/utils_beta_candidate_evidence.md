# `utils.beta_candidate_evidence`

<small>`utils/beta_candidate_evidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/beta_candidate_evidence.py)</small>

Fail-closed GitHub evidence primitives for immutable macOS Beta candidates.

**`REPOSITORY`** = `'BasedHardware/omi'`

**`TAG_RE`** = `re.compile('^v(?P<version>[0-9]+\\.[0-9]+\\.[0-9]+)\\+(?P<build>[1-9][0-9]*)-macos$')`

**`SHA256_RE`** = `re.compile('^sha256:[0-9a-f]{64}$')`

**`UTC_RFC3339_RE`** = `re.compile('^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\\.[0-9]{1,6})?Z$')`

**`_EXACT_DATETIME_TYPE`** = `datetime`


## class `BetaCandidateAdmissionError(ValueError)`

A candidate failed server-side Beta admission without mutable effects.

## class `GitHubBetaCandidateReader`

Read-only public GitHub view used before the Beta admission transaction.

### `async release(self, tag: str) -> dict[str, Any]`

### `async tag_sha(self, tag: str) -> str`

### `async is_merged_source(self, source_sha: str) -> bool`

### `async download(self, url: str) -> bytes`

**Internal methods**

### `_headers(self) -> dict[str, str]`

### `async _api(self, path: str) -> dict[str, Any]`

## Internal functions

### `_fail(message: str) -> NoReturn`

### `_timestamp(value: object) -> datetime`

### `_current_time(value: object) -> datetime`

### `_is_fresh(timestamp: datetime, now: datetime) -> bool`

### `_max_age_seconds() -> int`

### `_github_object(value: object, message: str) -> dict[str, Any]`

### `_github_objects(value: object, message: str) -> list[dict[str, Any]]`

### `_nonempty_string(value: object, message: str) -> str`

### `_release_assets(value: object) -> list[dict[str, Any]]`

### `_asset(assets: list[dict[str, Any]], name: str) -> dict[str, Any]`

### `_asset_url(asset: dict[str, Any], tag: str, name: str) -> str`

### `_asset_digest(asset: dict[str, Any]) -> str`

### `async _read_github(source: Any, method: str, *args: Any) -> Any`
