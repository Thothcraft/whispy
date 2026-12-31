# `utils.batch_pipeline.compute_client`

<small>`utils/batch_pipeline/compute_client.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/compute_client.py)</small>

Small OIDC spend-admission client for the GPU image; no legacy dependencies.

**`ADMISSION_DEADLINE_SECONDS`** = `8.0`

**`AUTHORIZE_TIMEOUT_SECONDS`** = `9`


## class `InvalidReceipt(ValueError)`

The authority replied, but did not supply a usable fenced receipt.

## class `ComputeClient`

### `__init__(self, base_url: str, audience: str, stage: str, *, token = None, send = None)`

### `__call__(self, leases: list[LeasedWork]) -> dict`

### `shadow_recover(self, segment_id: str) -> dict`

### `shadow_project(self, segment_id: str, payload: dict) -> dict`

Ephemeral body, one attempt; no queue, persisted transcript or retry.

## Functions

### `failure_outcome(error)`

### `from_env() -> ComputeClient`

### `shadow_from_env() -> ComputeClient`
