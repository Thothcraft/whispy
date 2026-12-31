# `utils.other.local_storage`

<small>`utils/other/local_storage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/local_storage.py)</small>

GCS client construction, plus the filesystem storage adapter used only by the owned local dev harness.

**`LOCAL_STORAGE_ROOT_ENV`** = `'OMI_LOCAL_STORAGE_ROOT'`

**`LOCAL_STORAGE_BASE_URL_ENV`** = `'OMI_LOCAL_STORAGE_BASE_URL'`

**`HARNESS_STATE_ROOT_ENV`** = `'OMI_HARNESS_STATE_ROOT'`

**`_IAM_SIGNING_SCOPES`** = `('https://www.googleapis.com/auth/cloud-platform',)`


## class `LocalBlob`

### `__init__(self, bucket: 'LocalBucket', name: str, generation: int | None = None)`

### `generation(self) -> int | None`

`@property`

### `path(self) -> Path`

`@property`

### `size(self) -> int | None`

`@property`

### `crc32c(self) -> str | None`

`@property`

### `public_url(self) -> str`

`@property`

### `exists(self, *_args, **_kwargs) -> bool`

### `reload(self, *_args, **_kwargs) -> None`

### `upload_from_filename(self, filename: str, *_args, **_kwargs) -> None`

### `download_to_filename(self, filename: str, *_args, **_kwargs) -> None`

### `upload_from_string(self, data: bytes | str, content_type: str | None = None, *_args, **_kwargs) -> None`

### `create_resumable_upload_session(self, *, content_type, size, if_generation_match, timeout, retry)`

### `download_as_bytes(self, *_args, **_kwargs) -> bytes`

### `delete(self, *_args, **_kwargs) -> None`

### `open(self, mode: str = 'rb', *_args, **_kwargs)`

### `generate_signed_url(self, *_args, **_kwargs) -> str`

### `make_public(self, *_args, **_kwargs) -> None`

### `patch(self, *_args, **_kwargs) -> None`

**Internal methods**

### `_metadata_path(self) -> Path`

`@property`

### `_check_generation(self, requested: int | None = None) -> None`

### `_set_properties(self, properties)`

## class `LocalBucket`

### `__init__(self, root: Path, name: str, client = None)`

### `path(self) -> Path`

`@property`

### `blob(self, name: str, generation: int | None = None) -> LocalBlob`

### `list_blobs(self, prefix: str = '', *_args, **_kwargs) -> Iterable[LocalBlob]`

### `copy_blob(self, blob: LocalBlob, destination_bucket: 'LocalBucket', new_name: str) -> LocalBlob`

## class `_LocalSessionResponse` *(internal)*

Decorators: `dataclass`

- **`status_code`** = `int`
- **`properties`** = `dict | None`

### `json(self)`

### `close(self)`

## class `_LocalSessionHTTP` *(internal)*

Disk-backed sessions survive client/worker loss. Lock cancel against finalize.

Tests may install before_request/after_request hooks to stage remote races;
production lake code uses exactly the same session transport contract.

### `__init__(self, client)`

### `create(self, blob, size, content_type, match)`

### `request(self, method, uri, *, data = b'', headers = None, **kwargs)`

## class `LocalStorageClient`

### `__init__(self, root: Path)`

### `from_env(cls) -> 'LocalStorageClient | None'`

`@classmethod`

### `bucket(self, name: str) -> LocalBucket`

### `get_bucket(self, name: str) -> LocalBucket`

## Functions

### `local_storage_root_from_env() -> Path | None`

Return the validated harness storage root, or ``None`` when disabled.

### `storage_client_project() -> str`

Project for a keyless GCS client: the customer-data pin, then the host project.

### `create_storage_client()`

### `gcs_http_pool_maxsize() -> int`

Connections per GCS host for one process's shared client (default 128).

urllib3's default pool keeps 10 connections per host, while one process's
storage executor runs 128 workers against the same client. The overflow
opened and discarded a connection per call ("Connection pool is full"), which
slowed pusher teardown drains past their bounds (2026-11-04 admission jam).

### `iam_signing_kwargs(client: Any) -> dict[str, str]`

Signer arguments that let ``Blob.generate_signed_url`` work on a keyless identity.

A JSON key signs V4 URLs locally. An attached Cloud Run service account or a
GKE Workload Identity holds only an access token, and ``generate_signed_url``
raises unless it is handed ``service_account_email`` + ``access_token``, in
which case it signs through IAM ``signBlob`` (the identity needs
``iam.serviceAccounts.signBlob`` on itself, and the token needs the
cloud-platform scope, which the storage client's own token lacks). Returns
``{}`` whenever the credentials can already sign, or are not real Google
credentials (local harness, test fakes), so the key path and fakes are
unchanged.

### `local_public_url(bucket_name: str | None, blob_name: str) -> str | None`

## Internal functions

### `_contained_path(root: Path, value: str, *, label: str) -> Path`

### `_safe_relative_path(value: str, *, label: str) -> PurePosixPath`

### `_configure_storage_transport(client)`

### `_size_http_pool(client)`

Mount a pool sized to executor concurrency; keep the default on failure.

### `_iam_signing_credentials(credentials: Any) -> Any`

The same identity as ``credentials`` with a scope IAM ``signBlob`` accepts.
