# `database.google_credentials`

<small>`database/google_credentials.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/google_credentials.py)</small>

**`RUNTIME_GOOGLE_CREDENTIALS_PATH`** = `Path('/tmp/omi-google-credentials.json')`

**`CUSTOMER_DATA_PROJECT_ENV`** = `'OMI_CUSTOMER_DATA_PROJECT'`


## Functions

### `customer_data_project() -> str | None`

The explicitly configured customer-data project for ADC deployments.

### `prepare_google_credentials() -> None`

### `customer_data_service_account() -> tuple[Any, str] | None`

Return the pinned customer-data ``(credentials, project)``, or ``None``.

``SERVICE_ACCOUNT_JSON`` wins when set (the legacy key path, kept as the
rollback). Otherwise ``OMI_CUSTOMER_DATA_PROJECT`` pins the project and the
credentials are ``None``, meaning "the runtime identity via ADC"; callers
pass that straight to the client constructor.

Dev GKE listen mounts both Workload Identity (parity-pack exporter) and the
runtime JSON SA (nik-164 / prod customer project). ADC can silently prefer
the pack WI identity, and ``GOOGLE_CLOUD_PROJECT`` can point at the compute
project (``based-hardware-dev``) while customer Firestore lives in
``based-hardware``. Callers that read user docs must pin the JSON SA and its
``project_id`` the same way Firebase Admin and GCS already do.

### `customer_entitlement_service_account() -> tuple[Any, str] | None`

Customer-data credentials for entitlements without retargeting ADC.

Listen/Python set ``SERVICE_ACCOUNT_JSON`` and pin every Firestore client.
Development desktop-backend mounts that same SA only at
``FIREBASE_AUTH_CREDENTIALS_PATH`` so Cloud Run ADC stays on
``GOOGLE_CLOUD_PROJECT`` (GCE / ``agentVm``). Quota, usage, and
subscription reads must still use the SA's ``project_id``. A keyless
desktop-backend (neither variable set) pins ADC to
``OMI_FIRESTORE_DATA_PLANE_PROJECT`` instead, returning ``(None, project)``.

## Internal functions

### `_write_credentials_file(raw_credentials: str) -> None`
