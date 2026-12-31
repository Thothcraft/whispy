# `utils.env_loader`

<small>`utils/env_loader.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/env_loader.py)</small>

Stage-aware backend environment loading.

Stages select committed template files (``backend/.env.<stage>``) for different
deployment contexts. Personal secrets live in ``backend/.env``, which always
loads last and overrides stage defaults.

Set ``OMI_ENV_STAGE`` to one of: ``prod``, ``dev``, ``local``, ``offline``.
When unset, only ``backend/.env`` is loaded (production / legacy behavior).
If ``OMI_ENV_STAGE`` is unset and ``PROVIDER_MODE=offline``, stage ``offline``
is inferred for harness compatibility.

**`VALID_STAGES`** = `frozenset({'prod', 'dev', 'local', 'offline'})`

**`_PROVIDER_SECRET_RE`** = `re.compile('(API_KEY|ACCESS_TOKEN|AUTH_TOKEN|SECRET|DEEPGRAM|OPENAI|ANTHROPIC|GROQ|ELEVENLABS|PINECONE)', re.IGNORECASE)`

**`_AUTH_CREDENTIAL_ENV_KEYS`** = `frozenset({'FIREBASE_AUTH_CREDENTIALS_PATH', 'GOOGLE_APPLICATION_CREDENTIALS', 'SERVICE_ACCOUNT_JSON'})`


## class `EnvStage(str, Enum)`

- **`PROD`** = `'prod'`
- **`DEV`** = `'dev'`
- **`LOCAL`** = `'local'`
- **`OFFLINE`** = `'offline'`

## Functions

### `backend_dir() -> Path`

### `is_provider_secret_key(key: str) -> bool`

### `firebase_admin_options(environ: dict[str, str] | None = None) -> dict[str, str] | None`

Return Firebase Admin options for the configured authentication project.

Dev services intentionally validate production Firebase identities while
their Google application credentials continue to select the dev data
project. Firebase Admin therefore needs the explicit auth project; Google
Cloud clients remain independently owned by ADC.

### `stage_from_env(environ: dict[str, str] | None = None) -> str | None`

Return the active stage name, or ``None`` when only ``backend/.env`` applies.

### `resolve_stage_from_env(environ: dict[str, str] | None = None) -> str | None`

Like :func:`stage_from_env`, but invalid values fall back to legacy loading.

### `stage_env_filename(stage: str) -> str`

### `stage_env_path(stage: str, base: Path | None = None) -> Path`

### `load_backend_env(base: Path | None = None) -> list[Path]`

Load stage defaults then personal ``backend/.env``. Returns loaded paths.

Precedence (highest first): existing shell/process env, personal ``.env``,
stage file defaults. Offline stage never loads provider credentials from disk.

When ``OMI_HARNESS_INSTANCE`` is set, the local dev harness has already
injected a complete child environment — skip all disk loading.

## Internal functions

### `_skip_env_key_for_auth_emulator(key: str) -> bool`

Do not load real Firebase credentials when the Auth emulator is active.

### `_apply_dotenv_file(path: Path, *, override: bool, exclude_provider_secrets: bool = False) -> None`
