# `services.app_review_config_lifecycle`

<small>`services/app_review_config_lifecycle.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/services/app_review_config_lifecycle.py)</small>

Bounded lifecycle for versions temporarily hidden during store review.

The app-review reader deliberately remains unaware of the metadata written here:
only ``hidden_versions`` is part of its serving contract. Metadata records who
owns each temporary hide and when it expires. A submission adopts a matching
pre-existing hide, and live or expired leases remove that exact version while
unmatched legacy hides remain untouched.

**`PROJECT_ID`** = `'based-hardware'`

**`APPLE_APP_ID`** = `'6502156163'`

**`ANDROID_PACKAGE`** = `'com.friend.ios'`

**`APPLE_API`** = `'https://api.appstoreconnect.apple.com/v1'`

**`PLAY_API`** = `'https://androidpublisher.googleapis.com/androidpublisher/v3/applications'`

**`APPLE_REVIEW_STATES`** = `frozenset({'WAITING_FOR_REVIEW', 'IN_REVIEW'})`

**`APPLE_CLEAR_STATES`** = `frozenset({'PENDING_DEVELOPER_RELEASE', 'READY_FOR_SALE', 'REJECTED'})`

**`DEFAULT_TTL`** = `timedelta(days=14)`

**`SECRET_NAMES`** = `{'submission': 'APP_REVIEW_CONFIG_SUBMISSION_TOKEN', 'apple': 'APP_REVIEW_ASC_API_KEY_JSON', 'play': 'APP_REVIEW_PLAY_SE`

**`PLATFORMS`** = `('ios', 'android')`

**`_CACHE_KEY_PREFIX`** = `'app_review_config:'`

**`_VISIBLE_VERSION_PATTERN`** = `re.compile('^(?:0|[1-9][0-9]*)\\.(?:0|[1-9][0-9]*)\\.(?:0|[1-9][0-9]*)(?:\\+[0-9]+)?$')`

**`_PLAY_RELEASE_NAME_VERSION_PATTERN`** = `re.compile('^\\s*v?((?:0|[1-9][0-9]*)\\.(?:0|[1-9][0-9]*)\\.(?:0|[1-9][0-9]*))(?=$|[\\s(\\[+])')`

**`SUBMISSION_SECRET_CACHE_TTL_SECONDS`** = `60`


## class `StoreCredentialsUnavailable(RuntimeError)`

A configured read-only store credential could not be loaded.

## class `SubmissionConfigConflict(RuntimeError)`

The submission receipt could not be associated with an active lease.

## Functions

### `is_recent_submission_timestamp(value: datetime, *, now: datetime | None = None) -> bool`

### `record_submission_config(config: dict[str, Any], *, platform: str, version: str, version_code: str | None, now: datetime) -> dict[str, Any]`

Add/refresh one temporary hide while preserving all unrelated fields.

### `expire_config_entries(config: dict[str, Any], *, now: datetime) -> tuple[dict[str, Any], int]`

Expire active TTLs; keep tombstones to prevent L4 re-hiding a long review.

### `reconcile_ios_config(config: dict[str, Any], *, version_states: dict[str, str], now: datetime) -> tuple[dict[str, Any], int, int]`

Apply ASC state and repair missing review hides. Returns config, repairs, clears.

### `reconcile_android_config(config: dict[str, Any], *, production_codes: set[str], pending_versions_by_code: dict[str, str] | None = None, now: datetime | None = None) -> tuple[dict[str, Any], int, int]`

Create first-sight hides and clear entries once production is completed.

### `report_lifecycle_alert(platform: str, reason: str, message: str) -> None`

### `load_secret(secret_name: str) -> str`

Read a Secret Manager value through the runtime identity; never log payloads.

### `load_submission_token() -> str`

Cache the Codemagic token briefly to bound unauthenticated Secret Manager reads.

### `submit_review_version(platform: str, version: str, version_code: str | None) -> dict[str, Any]`

### `run_app_review_config_sweep(*, now: datetime | None = None) -> dict[str, int]`

Run TTL first, then reconcile each platform independently and fail open.

## Internal functions

### `_now_utc() -> datetime`

### `_parse_time(value: object) -> datetime | None`

### `_iso(value: datetime) -> str`

### `_entries(config: dict[str, Any]) -> list[dict[str, Any]]`

### `_hidden(config: dict[str, Any]) -> list[Any]`

### `_same_visible_version(candidate: object, version: str) -> bool`

Match hidden versions exactly as the serving reader matches builds.

### `_append_hidden(hidden: list[Any], version: str) -> bool`

### `_remove_review_hidden(hidden: list[Any], entry: dict[str, Any]) -> bool`

### `_firestore_config(platform: str) -> dict[str, Any]`

### `_update_config(platform: str, transform: Callable[[dict[str, Any]], dict[str, Any]]) -> dict[str, Any]`

### `_apple_versions() -> dict[str, str]`

### `_play_release_version(name: object) -> str | None`

### `_play_production_state() -> tuple[set[str], dict[str, str]]`
