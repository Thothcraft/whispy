# `utils.listen_session_bootstrap`

<small>`utils/listen_session_bootstrap.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/listen_session_bootstrap.py)</small>

Listen WebSocket connect bootstrap — offload sync Firestore reads off the event loop.

## class `ListenConnectBase`

Decorators: `dataclass(frozen=True)`

- **`user_exists`** = `bool`
- **`user_has_credits`** = `bool`
- **`transcription_prefs`** = `Dict[str, Any]`
- **`fair_use_init_stage`** = `Optional[str]`
- **`fair_use_track_dg_usage`** = `bool`
- **`fair_use_dg_budget_exhausted`** = `bool`

## class `ListenConnectContext`

Decorators: `dataclass(frozen=True)`

- **`user_exists`** = `bool`
- **`user_has_credits`** = `bool`
- **`transcription_prefs`** = `Dict[str, Any]`
- **`single_language_mode`** = `bool`
- **`vocabulary`** = `List[str]`
- **`user_language_preference`** = `str`
- **`language`** = `str`
- **`translation_language`** = `Optional[str]`
- **`fair_use_init_stage`** = `Optional[str]`
- **`fair_use_track_dg_usage`** = `bool`
- **`fair_use_dg_budget_exhausted`** = `bool`

## Functions

### `project_listen_connect_decisions(*, language: str, onboarding_mode: bool, transcription_prefs: Dict[str, Any], stt_language: str) -> tuple[bool, List[str], str, Optional[str]]`

### `async load_listen_connect_base(uid: str, *, source: Optional[str], use_custom_stt: bool) -> ListenConnectBase`

Load connect-time Firestore state off the event loop.

### `finalize_listen_connect_context(base: ListenConnectBase, *, language: str, onboarding_mode: bool, stt_language: str) -> ListenConnectContext`

### `async load_listen_connect_context(uid: str, *, language: str, source: Optional[str], use_custom_stt: bool, onboarding_mode: bool, stt_language: str) -> ListenConnectContext`
