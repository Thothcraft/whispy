# `server.init_db`

<small>`server/init_db.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/init_db.py)</small>

Database initialization script.

This script ensures all required database tables exist.
Run this once during application startup.

## Functions

### `ensure_trained_model_table()`

Ensure the trained_model table exists.

### `ensure_approved_column()`

Ensure the approved column exists on the device table.

### `ensure_device_columns()`

Ensure every ``device`` ORM column exists on the prod table.

The prod ``device`` table predates several columns the ORM selects;
a missing column makes EVERY ``db.query(Device)`` raise
UndefinedColumn (500/503 on pairing, heartbeat, portal devices).
ADD COLUMN IF NOT EXISTS is a no-op once healthy.

### `ensure_product_core_schema()`

Apply small, idempotent schema improvements required by the product UI.

### `ensure_context_schema()`

Apply the context model + automation schema (Architecture §30–§35).

Idempotent — safe to run on every startup. Mirrors run_migrations.py,
which remains the manual fallback for one-off application.

### `ensure_face_schema()`

Apply the face-asset schema (face_basis + person_asset).

Idempotent — mirrors run_migrations.py. Without this the /v1/faces
endpoints 500 on a fresh DB.

### `ensure_device_deployment_table()`

Ensure the device_deployment table exists for pull-based model delivery.

### `ensure_node_channel_schema()`

Apply the node↔Brain channel schema (plans/CONTRACT.md §2–§4).

Idempotent — safe to run on every startup. Mirrors run_migrations.py.
Without this the /v1/node/ws, /v1/events, and /v1/usage endpoints 500
on a fresh DB.

### `ensure_spatial_schema()`

Apply the spatial layer schema (spaces, zones, device placement).

Idempotent — safe to run on every startup. Mirrors run_migrations.py.
Without this /api/spaces* 500s on a DB that predates the spatial
layer (prod).

### `ensure_subscription_schema()`

Apply the outbound webhook schema (event_subscription +
event_delivery). Mirrors run_migrations.py. Without these the
scheduler's event_delivery drain job errors every second and the
/v1/subscriptions endpoints 500.

### `ensure_calibration_schema()`

Apply the descriptor_calibration table — labeled baselines
uploaded by nodes (calibration/v1 docs). Idempotent — safe on
every startup; without it /v1/calibrations 500s.

### `ensure_privacy_billing_schema()`

Firebase identity link, privacy settings and omi-style usage counters.

### `initialize_database()`

Initialize all required database tables.
