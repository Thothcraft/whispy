# `utils.staging_fence`

<small>`utils/staging_fence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/staging_fence.py)</small>

Boot-time isolation fence for the staging deployment (contract (i)).

Staging runs ``OMI_ENV_STAGE=prod`` so it takes production code paths. Its
isolation therefore cannot come from stage strings; it comes from project,
database and IAM. This fence is the in-process half of that: when
``OMI_DEPLOYMENT=staging`` the process refuses to start if anything in its
environment points at the production data plane.

``assert_staging_isolation()`` must run before any Firestore, Redis or GCS
client is built. It is a no-op outside staging, cached after the first call,
and never logs or raises with an environment *value* — only variable names
and reason codes.

``PROD_DATA_PLANE_HASHES`` holds sha256 hex digests (never values) of
production identifiers that must never appear in a staging environment:
filled from ``ro-prod``/``ro-dev`` describes by lane 2.

**`STAGING_DEPLOYMENT`** = `'staging'`

**`STAGING_PROJECT`** = `'based-hardware-dev'`

**`STAGING_DATABASE`** = `'staging'`

**`STAGING_SA_DOMAIN`** = `f'@{STAGING_PROJECT}.iam.gserviceaccount.com'`

**`_PROD_REFERENCE`** = `re.compile('based-hardware(?!-dev)|hhibjajaja|208440318997|(?<![a-z0-9-])(?:[a-z0-9-]+\\.)*omi\\.me(?![a-z0-9-])', re.IG`

**`_IPV4`** = `re.compile('(?<![0-9.])(?:[0-9]{1,3}\\.){3}[0-9]{1,3}(?![0-9.])')`

**`_PROJECT_ENV`** = `('OMI_CUSTOMER_DATA_PROJECT', 'GOOGLE_CLOUD_PROJECT')`

**`_OPTIONAL_PROJECT_ENV`** = `('OMI_FIRESTORE_DATA_PLANE_PROJECT', 'GCLOUD_PROJECT', 'GCP_PROJECT', 'FIREBASE_PROJECT_ID')`

**`_KEY_CREDENTIAL_ENV`** = `('SERVICE_ACCOUNT_JSON', 'FIREBASE_AUTH_CREDENTIALS_PATH')`

**`_REQUIRED_EXPLICIT_ENV`** = `('BUCKET_PRIVATE_CLOUD_SYNC', 'MCP_AUTHORIZATION_SERVER_URL', 'LIFECYCLE_EMAIL_FROM_ADDRESS', 'SHARE_EMAIL_FROM_ADDRESS'`

**`PROD_JOBSTORE_NAMESPACE`** = `'batch_pipeline_prod'`

**`_PRODUCTION_MIRROR_CONTEXT`** = `{'OMI_DEPLOYMENT': 'prod', 'OMI_ENV_STAGE': 'prod', 'GOOGLE_CLOUD_PROJECT': 'based-hardware', 'OMI_CUSTOMER_DATA_PROJECT`

**`_OWNER_KEY`** = `re.compile('[0-9a-f]{64}')`

**`_MIRROR_SAMPLE_BPS`** = `re.compile('(?:[1-9][0-9]{0,3}|10000)')`

**`_MIRROR_SAMPLE_DOMAIN`** = `'omi:jobstore-production-mirror:v1:'`


## class `StagingFenceError(RuntimeError)`

Raised when a staging process is configured to reach production.

### `__init__(self, reasons: list[tuple[str, str]])`

## Functions

### `is_staging(env: Mapping[str, str] | None = None) -> bool`

### `jobstore_production_mirror_configured(env: Mapping[str, str] | None = None) -> bool`

Validate explicit production-mirror configuration; this does not admit any owner's rows.

A production factory may use this to build a lazy copy handle only after its copy, parity and erasure
paths enforce the owner cohort. Existing namespace-only callers remain production-refused. No default
database, project, deployment, cohort or Postgres target is inferred. This is a configuration check,
not proof of the live client's identity, database reachability, erasure readiness or release approval.

### `jobstore_production_context_matches(env: Mapping[str, str] | None = None) -> bool`

Exact production data-plane binding, independently of copying/owner admission.

### `jobstore_shadow_admits(namespace: str, env: Mapping[str, str] | None = None, *, owner_key: str | None = None) -> bool`

Admit staging/test shadow work, or one explicitly selected production owner.

Staging keeps the worker namespace ``batch_pipeline_prod``, so the namespace alone cannot tell staging
from prod. That namespace is admitted only in a staging deployment on the staging Firestore database;
the staging flag on any other database stays refused (L02-2).
Every namespace must also be explicitly named in JOBSTORE_SHADOW_NAMESPACES
(comma separated exact names; default empty, no wildcards).

Production additionally requires ``jobstore_production_mirror_configured`` and a canonical
``privacy_owner_key`` (64 lowercase hex characters). A versioned SHA256 bucket selects the owner's
entire cohort deterministically. Namespace-only callers, unknown owners and malformed configuration
remain refused, including a configured 10000-bps full cohort. Resolving row ownership, filtering shared
rows and erasing retained copies belong to the copy/erasure path; this helper does none of those.

### `jobstore_mirror_factory_admits(namespace: str) -> bool`

Allow a lazy production handle; individual upserts still require resolved-owner admission.

### `staging_violations(env: Mapping[str, str]) -> list[tuple[str, str]]`

Return ``(reason, variable_name)`` for every fence breach. Empty means isolated.

### `assert_staging_isolation(env: Mapping[str, str] | None = None, *, force: bool = False) -> None`

Refuse to start a staging process that can reach production. No-op elsewhere.

### `reset_for_tests() -> None`

## Internal functions

### `_metric()`

### `_production_mirror_sample_bps(env: Mapping[str, str]) -> int`

### `_sha(value: str) -> str`

### `_is_private_redis_host(host: str) -> bool`

### `_has_prod_address(text: str) -> bool`

### `_assert(env: Mapping[str, str]) -> None`
