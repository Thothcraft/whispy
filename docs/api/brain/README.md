# Thothcraft brain (edge + cloud relay) — API reference

The platform's backend: sensing ingestion, lane-timeline inference, coordination, app surface. Runs as edge profile (home server) and cloud profile (api.thothcraft.com relay).

## Architecture overview

thothcraft-brain is **the** backend of the thothcraft platform — the sensing,
inference, and app-serving service. One codebase, two deployment profiles:

- **Edge profile** — Docker deployment on a home server (the "Edge Brain").
  Receives sensor observations from room nodes over authenticated websockets,
  fuses them into the lane timeline (occupancy, presence, device activity),
  performs actuation, and serves the full API to clients on the LAN.
- **Cloud profile** — the always-on hosted deployment at
  `api.thothcraft.com`. Serves the same API surface publicly, acts as the
  device registry, and **relays** device-specific requests down to the owner's
  edge brain through the uplink tunnel.

### How the profiles coordinate

```
Phone / Mac / Linux apps
        │
        ▼
api.thothcraft.com   (cloud profile)
  • public endpoint + device registry
  • serves app-compat endpoints directly
  • relays device-bound requests downward
        │
        ▼ uplink tunnel (outbound-only, THOTH_CLOUD_URL)
Edge Brain  (home server, Docker)
  • lane timeline inference, occupancy fusion, actuation
  • ingests room nodes over the node websocket
  • serves the same API surface locally on the LAN
        ▲
        │ node websocket
Room nodes / ESP32 / wearables
```

Clients on the LAN may skip the cloud entirely and talk to the edge brain
directly; off-LAN clients go through the cloud relay. The phone pins the
relay to the `api.thothcraft.com` origin and rejects anything else.

### The brain is also the app backend

`server/v1/app_compat.py` implements the mobile/desktop app surface —
conversations, memories, action items, folders, people — with documents
stored per user so data created on any device (phone, desktop, room node)
appears in one shared history. **This supersedes the omi-style backend** in
the apps repo (see [its reference](api/backend/README.md) for why that code
still exists).

Major subsystems, by directory:

- `server/` — the FastAPI application: node ingestion, client API, app-compat
  surface, device registry, calibration, audit, auth.
- `aiagent/` — the LLM layer: context inference over the fused timeline,
  prompt construction, provider routing.
- `coordination/` — multi-node coordination: merging observations from
  several rooms into one coherent occupancy/presence picture.

The node-facing wire protocol is versioned — see the observation contract in
the [Thoth node docs](thoth/observation-contract-v1.md).

**140 modules · 332 classes/types · 755 public functions**

## Modules

### `aiagent/context/`

- [`aiagent.context.extractor`](api/brain/aiagent_context_extractor.md) — 0 classes/types, 3 functions
- [`aiagent.context.page`](api/brain/aiagent_context_page.md) — 0 classes/types, 1 functions
- [`aiagent.context.reference`](api/brain/aiagent_context_reference.md) — 0 classes/types, 1 functions

### `aiagent/functions/`

- [`aiagent.functions.metadata`](api/brain/aiagent_functions_metadata.md) — 0 classes/types, 2 functions
- [`aiagent.functions.registry`](api/brain/aiagent_functions_registry.md) — 1 classes/types, 0 functions
- [`aiagent.functions.schema.device_control`](api/brain/aiagent_functions_schema_device_control.md) — 0 classes/types, 3 functions
- [`aiagent.functions.schema.list_file`](api/brain/aiagent_functions_schema_list_file.md) — 0 classes/types, 1 functions
- [`aiagent.functions.schema.read_file`](api/brain/aiagent_functions_schema_read_file.md) — 0 classes/types, 1 functions
- [`aiagent.functions.schema.twilio`](api/brain/aiagent_functions_schema_twilio.md) — 1 classes/types, 1 functions
- [`aiagent.functions.schema.weather`](api/brain/aiagent_functions_schema_weather.md) — 1 classes/types, 1 functions
- [`aiagent.functions.schema.write_file`](api/brain/aiagent_functions_schema_write_file.md) — 0 classes/types, 1 functions

### `aiagent/handler/`

- [`aiagent.handler.cli`](api/brain/aiagent_handler_cli.md) — 0 classes/types, 3 functions
- [`aiagent.handler.query`](api/brain/aiagent_handler_query.md) — 0 classes/types, 4 functions

### `aiagent/memory/`

- [`aiagent.memory.client`](api/brain/aiagent_memory_client.md) — 0 classes/types, 1 functions
- [`aiagent.memory.loader`](api/brain/aiagent_memory_loader.md) — 0 classes/types, 1 functions
- [`aiagent.memory.memory_manager`](api/brain/aiagent_memory_memory_manager.md) — 3 classes/types, 0 functions
- [`aiagent.memory.saver`](api/brain/aiagent_memory_saver.md) — 0 classes/types, 1 functions

### `aiagent/tools/`

- [`aiagent.tools.structured_output`](api/brain/aiagent_tools_structured_output.md) — 1 classes/types, 0 functions
- [`aiagent.tools.voice`](api/brain/aiagent_tools_voice.md) — 1 classes/types, 1 functions

### `server/`

- [`server.actuation`](api/brain/server_actuation.md) — 0 classes/types, 4 functions
- [`server.audit`](api/brain/server_audit.md) — 0 classes/types, 1 functions
- [`server.auth`](api/brain/server_auth.md) — 2 classes/types, 12 functions
- [`server.automation`](api/brain/server_automation.md) — 2 classes/types, 1 functions
- [`server.calibration`](api/brain/server_calibration.md) — 0 classes/types, 1 functions
- [`server.check_admin`](api/brain/server_check_admin.md) — 0 classes/types, 1 functions
- [`server.config`](api/brain/server_config.md) — 1 classes/types, 1 functions
- [`server.create_gad_user`](api/brain/server_create_gad_user.md) — 0 classes/types, 2 functions
- [`server.create_test_users`](api/brain/server_create_test_users.md) — 0 classes/types, 2 functions
- [`server.data_validation`](api/brain/server_data_validation.md) — 15 classes/types, 2 functions
- [`server.db`](api/brain/server_db.md) — 45 classes/types, 4 functions
- [`server.db_health_monitor`](api/brain/server_db_health_monitor.md) — 1 classes/types, 4 functions
- [`server.desktop_chat`](api/brain/server_desktop_chat.md) — 1 classes/types, 1 functions
- [`server.desktop_media`](api/brain/server_desktop_media.md) — 2 classes/types, 8 functions
- [`server.edge`](api/brain/server_edge.md) — 5 classes/types, 20 functions
- [`server.edge_uplink`](api/brain/server_edge_uplink.md) — 2 classes/types, 1 functions
- [`server.entitlements`](api/brain/server_entitlements.md) — 0 classes/types, 8 functions
- [`server.event_bus`](api/brain/server_event_bus.md) — 0 classes/types, 4 functions
- [`server.event_delivery`](api/brain/server_event_delivery.md) — 0 classes/types, 2 functions
- [`server.file_type_detector`](api/brain/server_file_type_detector.md) — 3 classes/types, 6 functions
- [`server.firebase_auth`](api/brain/server_firebase_auth.md) — 0 classes/types, 5 functions
- [`server.inference_auth`](api/brain/server_inference_auth.md) — 0 classes/types, 5 functions
- [`server.init_db`](api/brain/server_init_db.md) — 0 classes/types, 13 functions
- [`server.inventory`](api/brain/server_inventory.md) — 0 classes/types, 1 functions
- [`server.lab_grader`](api/brain/server_lab_grader.md) — 4 classes/types, 3 functions
- [`server.local_media`](api/brain/server_local_media.md) — 0 classes/types, 5 functions
- [`server.logging_config`](api/brain/server_logging_config.md) — 1 classes/types, 4 functions
- [`server.main`](api/brain/server_main.md) — 2 classes/types, 7 functions
- [`server.model_contract`](api/brain/server_model_contract.md) — 1 classes/types, 2 functions
- [`server.optimize_db`](api/brain/server_optimize_db.md) — 0 classes/types, 3 functions
- [`server.plans`](api/brain/server_plans.md) — 0 classes/types, 12 functions
- [`server.privacy`](api/brain/server_privacy.md) — 0 classes/types, 4 functions
- [`server.pro_config`](api/brain/server_pro_config.md) — 1 classes/types, 0 functions
- [`server.remote_desktop`](api/brain/server_remote_desktop.md) — 8 classes/types, 13 functions
- [`server.run_migrations`](api/brain/server_run_migrations.md) — 0 classes/types, 2 functions
- [`server.schemas`](api/brain/server_schemas.md) — 2 classes/types, 0 functions
- [`server.seed_admin`](api/brain/server_seed_admin.md) — 0 classes/types, 2 functions
- [`server.services`](api/brain/server_services.md) — 0 classes/types, 8 functions
- [`server.setup_stripe`](api/brain/server_setup_stripe.md) — 0 classes/types, 1 functions
- [`server.startup`](api/brain/server_startup.md) — 0 classes/types, 3 functions
- [`server.storage`](api/brain/server_storage.md) — 0 classes/types, 10 functions
- [`server.test_login`](api/brain/server_test_login.md) — 0 classes/types, 1 functions
- [`server.test_roles`](api/brain/server_test_roles.md) — 0 classes/types, 1 functions
- [`server.test_stripe`](api/brain/server_test_stripe.md) — 0 classes/types, 1 functions
- [`server.utils`](api/brain/server_utils.md) — 0 classes/types, 1 functions
- [`server.verify_admin_password`](api/brain/server_verify_admin_password.md) — 0 classes/types, 1 functions

### `server/endpoints/`

- [`server.endpoints.activity_endpoints`](api/brain/server_endpoints_activity_endpoints.md) — 0 classes/types, 2 functions
- [`server.endpoints.admin_endpoints`](api/brain/server_endpoints_admin_endpoints.md) — 3 classes/types, 12 functions
- [`server.endpoints.ai_endpoints`](api/brain/server_endpoints_ai_endpoints.md) — 2 classes/types, 1 functions
- [`server.endpoints.auth_endpoints`](api/brain/server_endpoints_auth_endpoints.md) — 7 classes/types, 7 functions
- [`server.endpoints.dataset_endpoints`](api/brain/server_endpoints_dataset_endpoints.md) — 6 classes/types, 28 functions
- [`server.endpoints.device_endpoints`](api/brain/server_endpoints_device_endpoints.md) — 1 classes/types, 37 functions
- [`server.endpoints.file_endpoints`](api/brain/server_endpoints_file_endpoints.md) — 2 classes/types, 21 functions
- [`server.endpoints.folders`](api/brain/server_endpoints_folders.md) — 8 classes/types, 13 functions
- [`server.endpoints.labs_endpoints`](api/brain/server_endpoints_labs_endpoints.md) — 0 classes/types, 6 functions
- [`server.endpoints.models`](api/brain/server_endpoints_models.md) — 25 classes/types, 0 functions
- [`server.endpoints.network_endpoints`](api/brain/server_endpoints_network_endpoints.md) — 4 classes/types, 11 functions
- [`server.endpoints.node_ws`](api/brain/server_endpoints_node_ws.md) — 8 classes/types, 16 functions
- [`server.endpoints.resumable_upload`](api/brain/server_endpoints_resumable_upload.md) — 4 classes/types, 7 functions
- [`server.endpoints.sensor_endpoints`](api/brain/server_endpoints_sensor_endpoints.md) — 3 classes/types, 6 functions
- [`server.endpoints.spatial_endpoints`](api/brain/server_endpoints_spatial_endpoints.md) — 3 classes/types, 11 functions
- [`server.endpoints.stripe_endpoints`](api/brain/server_endpoints_stripe_endpoints.md) — 0 classes/types, 13 functions
- [`server.endpoints.system_endpoints`](api/brain/server_endpoints_system_endpoints.md) — 1 classes/types, 5 functions
- [`server.endpoints.validation_endpoints`](api/brain/server_endpoints_validation_endpoints.md) — 3 classes/types, 7 functions
- [`server.endpoints.webhook_endpoints`](api/brain/server_endpoints_webhook_endpoints.md) — 0 classes/types, 4 functions

### `server/schemas/`

- [`server.schemas.ai`](api/brain/server_schemas_ai.md) — 5 classes/types, 0 functions
- [`server.schemas.auth`](api/brain/server_schemas_auth.md) — 11 classes/types, 0 functions
- [`server.schemas.files`](api/brain/server_schemas_files.md) — 10 classes/types, 0 functions
- [`server.schemas.health`](api/brain/server_schemas_health.md) — 1 classes/types, 0 functions
- [`server.schemas.twilio`](api/brain/server_schemas_twilio.md) — 11 classes/types, 0 functions

### `server/sensors/`

- [`server.sensors.base`](api/brain/server_sensors_base.md) — 8 classes/types, 1 functions
- [`server.sensors.data_collector`](api/brain/server_sensors_data_collector.md) — 2 classes/types, 2 functions
- [`server.sensors.sensor_camera`](api/brain/server_sensors_sensor_camera.md) — 1 classes/types, 0 functions
- [`server.sensors.sensor_csi`](api/brain/server_sensors_sensor_csi.md) — 1 classes/types, 0 functions
- [`server.sensors.sensor_imu`](api/brain/server_sensors_sensor_imu.md) — 1 classes/types, 0 functions
- [`server.sensors.sensor_microphone`](api/brain/server_sensors_sensor_microphone.md) — 1 classes/types, 0 functions
- [`server.sensors.sensor_radar`](api/brain/server_sensors_sensor_radar.md) — 1 classes/types, 0 functions

### `server/thoth/`

- [`server.thoth.attention`](api/brain/server_thoth_attention.md) — 0 classes/types, 1 functions
- [`server.thoth.city`](api/brain/server_thoth_city.md) — 0 classes/types, 7 functions
- [`server.thoth.cognition`](api/brain/server_thoth_cognition.md) — 0 classes/types, 5 functions
- [`server.thoth.companion`](api/brain/server_thoth_companion.md) — 10 classes/types, 10 functions
- [`server.thoth.compat`](api/brain/server_thoth_compat.md) — 0 classes/types, 5 functions
- [`server.thoth.conversation`](api/brain/server_thoth_conversation.md) — 2 classes/types, 0 functions
- [`server.thoth.desktop`](api/brain/server_thoth_desktop.md) — 1 classes/types, 5 functions
- [`server.thoth.events`](api/brain/server_thoth_events.md) — 1 classes/types, 0 functions
- [`server.thoth.gateway`](api/brain/server_thoth_gateway.md) — 9 classes/types, 25 functions
- [`server.thoth.google`](api/brain/server_thoth_google.md) — 2 classes/types, 3 functions
- [`server.thoth.inference`](api/brain/server_thoth_inference.md) — 0 classes/types, 5 functions
- [`server.thoth.interests`](api/brain/server_thoth_interests.md) — 0 classes/types, 1 functions
- [`server.thoth.persona`](api/brain/server_thoth_persona.md) — 1 classes/types, 0 functions
- [`server.thoth.plugins`](api/brain/server_thoth_plugins.md) — 0 classes/types, 2 functions
- [`server.thoth.runtime`](api/brain/server_thoth_runtime.md) — 1 classes/types, 2 functions
- [`server.thoth.scheduler`](api/brain/server_thoth_scheduler.md) — 1 classes/types, 0 functions
- [`server.thoth.tasks`](api/brain/server_thoth_tasks.md) — 3 classes/types, 7 functions
- [`server.thoth.voice`](api/brain/server_thoth_voice.md) — 1 classes/types, 4 functions
- [`server.thoth.working_context`](api/brain/server_thoth_working_context.md) — 3 classes/types, 0 functions

### `server/utils/`

- [`server.utils.capture_container`](api/brain/server_utils_capture_container.md) — 0 classes/types, 6 functions
- [`server.utils.crypto_utils`](api/brain/server_utils_crypto_utils.md) — 0 classes/types, 1 functions
- [`server.utils.error_handler`](api/brain/server_utils_error_handler.md) — 3 classes/types, 7 functions
- [`server.utils.logging_utils`](api/brain/server_utils_logging_utils.md) — 0 classes/types, 12 functions
- [`server.utils.rate_limit`](api/brain/server_utils_rate_limit.md) — 0 classes/types, 2 functions
- [`server.utils.supabase_storage`](api/brain/server_utils_supabase_storage.md) — 0 classes/types, 12 functions

### `server/v1/`

- [`server.v1.app_compat`](api/brain/server_v1_app_compat.md) — 1 classes/types, 46 functions
- [`server.v1.auth_oauth`](api/brain/server_v1_auth_oauth.md) — 0 classes/types, 5 functions
- [`server.v1.automation`](api/brain/server_v1_automation.md) — 1 classes/types, 9 functions
- [`server.v1.chat`](api/brain/server_v1_chat.md) — 6 classes/types, 9 functions
- [`server.v1.context`](api/brain/server_v1_context.md) — 4 classes/types, 21 functions
- [`server.v1.context_builder`](api/brain/server_v1_context_builder.md) — 2 classes/types, 12 functions
- [`server.v1.context_infer`](api/brain/server_v1_context_infer.md) — 1 classes/types, 5 functions
- [`server.v1.edge_codex`](api/brain/server_v1_edge_codex.md) — 2 classes/types, 1 functions
- [`server.v1.edge_timeline`](api/brain/server_v1_edge_timeline.md) — 7 classes/types, 24 functions
- [`server.v1.face_basis`](api/brain/server_v1_face_basis.md) — 0 classes/types, 10 functions
- [`server.v1.faces`](api/brain/server_v1_faces.md) — 2 classes/types, 6 functions
- [`server.v1.local_activity`](api/brain/server_v1_local_activity.md) — 1 classes/types, 4 functions
- [`server.v1.local_tasks`](api/brain/server_v1_local_tasks.md) — 3 classes/types, 5 functions
- [`server.v1.mapping`](api/brain/server_v1_mapping.md) — 0 classes/types, 6 functions
- [`server.v1.payments`](api/brain/server_v1_payments.md) — 3 classes/types, 10 functions
- [`server.v1.privacy`](api/brain/server_v1_privacy.md) — 2 classes/types, 4 functions
- [`server.v1.router`](api/brain/server_v1_router.md) — 0 classes/types, 22 functions
- [`server.v1.schemas`](api/brain/server_v1_schemas.md) — 19 classes/types, 0 functions
- [`server.v1.subscriptions`](api/brain/server_v1_subscriptions.md) — 1 classes/types, 5 functions
