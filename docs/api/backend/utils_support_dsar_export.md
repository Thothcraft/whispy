# `utils.support.dsar_export`

<small>`utils/support/dsar_export.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/support/dsar_export.py)</small>

``dsar export``: an operator-side GDPR Article 15 data copy for one account.

    scripts/support/ops.py ... dsar export UID --approval NOTE_ID [--audio/--no-audio] [--url-days 7] [--apply]

The JSON body is produced by the same code path as the in-app "Export All Data"
(``GET /v1/users/export`` -> ``services.users.data_export.iter_user_data_export``),
so the operator copy contains exactly what the owner would download. With
``--audio`` the account's retained audio objects under ``chunks/{uid}/`` and
``playback/{uid}/`` in the private-cloud-sync bucket are added; encrypted chunk
objects are decrypted one object at a time with ``utils.encryption`` and kept in
their stored codec.

Without ``--apply`` the command is a dry run: it builds the export locally to
count sections and lists audio objects, and writes nothing to GCS. With
``--apply`` it streams a zip to a local temp file, uploads it to
``gs://based-hardware-privacy-exports/{ticket}/{uid[:6]}-{UTC}.zip`` with
``if_generation_match=0`` and returns a V4 signed GET URL signed through IAM
``signBlob`` with the operator's credentials (never a JSON key).

**`EXPORT_BUCKET`** = `'based-hardware-privacy-exports'`

**`MAX_URL_DAYS`** = `7`

**`DEFAULT_URL_DAYS`** = `7`

**`AUDIO_PREFIXES`** = `('chunks', 'playback')`

**`CHUNK_EXTENSIONS`** = `('.batch.enc', '.batch.bin', '.opus.enc', '.opus', '.enc', '.bin')`

**`PLAYBACK_EXTENSIONS`** = `('.mp3',)`

**`DEFAULT_MEMORIES_RECORDINGS_BUCKET`** = `'memories-recordings'`

**`RECORDING_EXTENSIONS`** = `('.wav',)`

**`_DECRYPTED_SUFFIX`** = `{'batch.enc': '.batch.bin', 'opus.enc': '.opus', 'enc': '.bin'}`

**`_SUMMARY_SECTIONS`** = `('conversations', 'memories', 'chat_messages', 'action_items', 'people')`

**`_SINGLE_RECORD_SECTIONS`** = `frozenset({'profile'})`

**`_COPY_CHUNK`** = `1024 * 1024`

**`_TICKET_RE`** = `re.compile('^[A-Za-z0-9._-]{1,128}$')`

**`_CLOUD_PLATFORM_SCOPE`** = `'https://www.googleapis.com/auth/cloud-platform'`


## class `DsarExportError(RuntimeError)`

The export request is invalid or could not be completed safely.

## class `SectionCounter`

Count top-level export sections from a JSON text stream in O(depth) memory.

A top-level array counts its elements; a top-level object whose values are
arrays (``task_data``, ``jit_data``...) counts each array; any other
top-level object counts as one record. Scalars (``export_complete``) are
not sections.

### `__init__(self) -> None`

### `feed(self, text: str) -> None`

**Internal methods**

### `_on_value(self, ch: str) -> None`

## class `_HashingWriter` *(internal)*

File-like wrapper that hashes and counts what passes through it.

### `__init__(self, target: IO[bytes]) -> None`

### `write(self, data: bytes) -> int`

## Functions

### `register(groups: Any) -> None`

### `export(args: argparse.Namespace, ctx: ActionContext, record: ActionRecord) -> dict[str, Any]`

## Internal functions

### `_credentials() -> Any`

Operator ADC with the cloud-platform scope (needed for IAM signBlob).

### `_storage_client() -> Any`

### `_export_chunks(uid: str) -> Iterator[str]`

The in-app export body, eagerly validated and spooled by the service.

### `_decrypt_audio(data: bytes, uid: str) -> bytes`

### `_now() -> datetime`

### `_url_days(value: str) -> int`

### `_section_totals(counts: dict[str, Any]) -> dict[str, int]`

Flatten nested section counts to one integer per top-level section.

### `_audio_blobs(client: Any, uid: str) -> list[Any]`

### `_memories_recordings_bucket() -> str`

### `_audio_member_name(blob_name: str, uid: str, decrypted: bool) -> str`

### `_file_sha256(path: str) -> tuple[str, int]`

### `_spool_export(uid: str, target: IO[bytes]) -> tuple[SectionCounter, str, int]`

### `_readme(*, generated_at: datetime, sections: dict[str, int], include_audio: bool, audio_decrypted: int, audio_raw: int, audio_undecryptable: list[str]) -> str`

### `_build_zip(uid: str, zip_path: str, *, include_audio: bool, client: Any | None) -> dict[str, Any]`

### `_signing_kwargs(credentials: Any) -> dict[str, str]`

### `_summary_sections(sections: dict[str, int]) -> dict[str, int]`

Content-free section counts that fit the audit summary's flat scalar shape.

### `_validate(args: argparse.Namespace, ctx: ActionContext) -> tuple[str, str, int]`
