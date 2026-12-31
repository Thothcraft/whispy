# `utils.external_oauth.admission`

<small>`utils/external_oauth/admission.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/external_oauth/admission.py)</small>

Fail-closed admission for production OAuth clients and scope evidence.

**`_EVIDENCE_DOMAIN`** = `b'omi.external_oauth.admission-evidence.v1'`

**`_EVIDENCE_ITERATIONS`** = `200000`


## class `AdmissionDenied(RuntimeError)`

## class `DeploymentFacts`

Decorators: `dataclass(frozen=True)`

- **`environment`** = `str`
- **`project_number`** = `str`
- **`oauth_client_id`** = `str`
- **`redirect_uri`** = `str`

## class `AdmittedClient`

Decorators: `dataclass(frozen=True)`

- **`connector`** = `Connector`
- **`project_alias`** = `str`
- **`client_alias`** = `str`
- **`redirect_uri`** = `str`

## Functions

### `load_manifest(path: Path) -> Mapping[str, object]`

### `admit_connector(manifest: Mapping[str, object], connector: Connector, facts: DeploymentFacts, *, now_iso_date: str) -> AdmittedClient`

## Internal functions

### `_digest(value: str) -> str`
