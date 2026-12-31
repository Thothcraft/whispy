# `utils.llm.screen_task_admission`

<small>`utils/llm/screen_task_admission.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/screen_task_admission.py)</small>

Runtime ops stop and macOS build floor for screen-task admission.

**`SCREEN_TASK_BUILD_FLOOR_REFUSALS_TOTAL`** = `Counter('omi_screen_task_build_floor_refusals_total', 'Screen-task requests refused because an identified macOS build is`

**`DEFAULT_SCREEN_TASK_MIN_MACOS_BUILD`** = `12435`

**`SCREEN_TASK_MIN_MACOS_BUILD_ENV`** = `'SCREEN_TASK_MIN_MACOS_BUILD'`

**`BUILD_FLOOR_ERROR`** = `'screen_task_build_below_floor'`

**`_BUILD_FLOOR_SURFACES`** = `frozenset({'gate', 'admission', 'proxy'})`


## Functions

### `screen_task_stopped() -> bool`

### `screen_task_min_macos_build() -> int`

### `screen_task_build_floor_refusal(headers: Mapping[str, str], surface: str) -> HTTPException | None`

Refuse one positively identified macOS build below the floor.

Unidentified, unparseable, conflicting, and non-macOS callers return None
and stay on the existing path. The body is a typed non-retryable 409.

### `enforce_flagged_screen_task_proxy(headers: Mapping[str, str]) -> None`

Stop or build-floor refusal for a flagged screenshot, before provider work.

### `check_screen_task_limit(uid: str, policy: str) -> None`
