# `server.privacy`

<small>`server/privacy.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/privacy.py)</small>

Privacy-first settings and consent gates (NFR-PRV-01).

Raw content (audio, transcripts, raw sensor minutes) is processed and
stored on the user's Room1. Brain accepts raw content, or processes it in
the cloud, only with explicit consent:

* ``raw_upload``        — device-originated raw sensor/minute uploads
* ``cloud_processing``  — cloud STT/LLM/TTS on user content (``/v1/chat*``)
* ``cloud_backup``      — encrypted backups stored in Brain storage
* ``analytics``         — product analytics beyond operational metrics

Accounts created before privacy-first (``privacy_json IS NULL``) keep their
previous behaviour until the user saves settings; new accounts (Firebase
sign-up) start with everything off.

**`KEYS`** = `('raw_upload', 'cloud_processing', 'cloud_backup', 'analytics')`

**`LEGACY_DEFAULTS`** = `{key: True for key in KEYS}`

**`STRICT_DEFAULTS`** = `{key: False for key in KEYS}`


## Functions

### `settings(user: Any) -> Dict[str, Any]`

### `update(user: Any, changes: Dict[str, Any]) -> Dict[str, Any]`

### `allowed(user: Any, key: str) -> bool`

### `require(user: Any, key: str) -> None`

403 unless the user consented to ``key``.
