# `routers.firmware`

<small>`routers/firmware.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/firmware.py)</small>

**`FIRMWARE_TAG_PATTERN`** = `re.compile('^(?:Omi_CV1|Omi_DK2|OmiGlass|OpenGlass|Friend)_v[0-9]+(?:\\.[0-9]+){1,2}$', re.IGNORECASE)`

**`AUDIENCE_UIDS_KEY`** = `'allow_uid_sha256'`

**`AUDIENCE_CHANNELS_KEY`** = `'channels'`

**`_UID_SHA256_PATTERN`** = `re.compile('^[0-9a-f]{64}$')`


## class `DeviceModel(int, Enum)`

- **`OMI_DEVKIT_1`** = `1`
- **`OMI_DEVKIT_2`** = `2`
- **`OPEN_GLASS`** = `3`
- **`OMI_CV1`** = `4`
- **`OMI_GLASS`** = `5`

## class `FirmwareVersionResponse(BaseModel)`

- **`version`** = `str | None`
- **`min_version`** = `str | None`
- **`min_app_version`** = `str | None`
- **`min_app_version_code`** = `str | None`
- **`zip_url`** = `str | None`
- **`draft`** = `bool`
- **`ota_update_steps`** = `List[str]`
- **`is_legacy_secure_dfu`** = `bool`
- **`changelog`** = `str | List[str]`

## class `ReleaseAudience`

Who is asking: the hashed uid when the request was authenticated, and the app channel.

Decorators: `dataclass(frozen=True)`

- **`uid_sha256`** = `Optional[str]`
- **`channel`** = `str`

## Functions

### `async get_latest_version(device_model: str, firmware_revision: str, hardware_revision: str, manufacturer_name: str, device_id: Optional[str] = None, request: Request = None)`

`@router.get('/v2/firmware/latest', response_model=FirmwareVersionResponse)`

Return the newest eligible update using stable device rollout cohorts.

device_id is the hex SHA-256 of the device's normalized DIS serial, never the
raw serial. Omit it when no serial is available; unidentified clients cannot
receive partial rollouts. Blocked releases are never offered. Releases with an
audience (allow_uid_sha256, channels) also read the caller's token and app channel.

### `async get_stable_version(device_model: str)`

`@router.get('/v2/firmware/stable', response_model=FirmwareVersionResponse)`

Return the latest stable firmware for a device, regardless of current version.

Used for rolling back to the official stable firmware after flashing custom firmware.

### `async get_firmware_version(device_model: str, version: str)`

`@router.get('/v2/firmware/version', response_model=FirmwareVersionResponse)`

Return the OTA metadata for a specific published firmware version of a device.

Complements /v2/firmware/stable by making any individual published build addressable, e.g. to pin
or roll a device back to a known-good earlier version, or for QA/support to flash a named build.
Explicit requests ignore rollout_percent for support/reverts, but blocked releases return 404.

## Internal functions

### `_get_device_by_model_number(device_model: str)`

### `_parse_firmware_version(version_str: Optional[str]) -> Optional[Tuple[int, ...]]`

Parses a firmware version string (e.g., "v1.2.3" or "1.2.3") into a tuple of integers.
Returns None for empty/invalid/unparsable strings. Callers MUST treat None as
"version unknown" — not as (0, 0, 0) — otherwise an empty current_firmware
matches every legacy release and surfaces a stale upgrade prompt to users
whose actual firmware is current.

### `_get_release_prefix(device: DeviceModel) -> str`

Map device model to GitHub release tag prefix.

### `_parse_list(raw) -> Optional[List[str]]`

### `_audience_match(kv: Dict, audience: Optional[ReleaseAudience]) -> Optional[bool]`

True/False for a valid audience policy, None when it is malformed.

### `_release_is_eligible(kv: Dict, device_id: Optional[str], *, ignore_rollout_percent: bool = False, audience: Optional[ReleaseAudience] = None) -> bool`

Stable nested cohorts. Missing policy preserves published-release behavior.

Unidentified clients can receive legacy or 100% releases, never partial cohorts.
Invalid explicit policies fail closed so a typo cannot expand a rollout.
Explicit version requests ignore rollout_percent, but always honor blocked.

### `_find_candidate_releases(releases: List[Dict], release_prefix: str, current_firmware_tuple: Optional[Tuple[int, ...]] = None, device_id: Optional[str] = None, *, ignore_rollout_percent: bool = False, audience: Optional[ReleaseAudience] = None) -> List[Dict]`

Filter releases matching the device prefix.

When current_firmware_tuple is provided, only returns releases newer than
the current version that meet minimum firmware requirements (update flow).
When None, returns all valid releases (stable/rollback flow).

### `_find_release_by_version(releases: List[Dict], release_prefix: str, target_firmware_tuple: Tuple[int, ...]) -> Optional[Dict]`

Return the release whose release_firmware_version equals the target, or None.

Reuses _find_candidate_releases (current=None) for the device-prefix / draft / prerelease / tag
filtering, sorts newest-published first (matching get_stable/get_latest) so the result is
deterministic if two releases ever advertise the same version, then matches the exact target. An
unparseable stored version simply won't equal the (already-validated) target, so it is skipped.
Ignores rollout_percent for support/reverts; blocked releases remain unavailable.

### `_extract_firmware_response(device: DeviceModel, release: Dict) -> Dict`

Extract firmware details and download asset from a GitHub release.

### `async _request_audience(request: Optional[Request], releases: List[Dict]) -> ReleaseAudience`

The caller's audience. The token is verified only when some release has a uid allowlist.

An absent or invalid token just means no uid: the update check stays anonymous-safe.

### `_verified_uid(authorization: Optional[str]) -> Optional[str]`
