# Mobile app (Flutter) — API reference

The companion app's Dart/Flutter codebase under `lib/`.

## Architecture overview

The Flutter companion app (Android/iOS) is the owner's window into the
platform: it renders the lane timeline fused by the edge brain, hosts the
companion workspace, manages wearable devices (PineTime watch, omi necklace),
and captures the owner's side of conversations.

Major layers under `lib/`:

- **`thoth/`** — the thothcraft-specific surface: edge timeline home, lane
  events, watch DFU (firmware updates over BLE), device pairing, the gateway
  client that reaches the owner's brain through the cloud relay.
- **`pages/`** — top-level app screens (home, conversations, memories,
  settings) and their widgets.
- **`services/`** — capture, BLE, microphone arbitration, sync, auth. Capture
  ownership is documented in `services/capture/OWNERSHIP.md` in the repo.
- **`backend/`** — HTTP/WebSocket client layer for the cloud backend,
  including the typed API-result migration described in
  `backend/http/API_RESULTS.md`.
- **`providers/`** — state management.
- **`models/`** — data classes shared across layers.

Generated code (`gen/`, `l10n/`, `*.g.dart`) is excluded from this reference —
it is machine-produced by build_runner/gen-l10n and carries no hand-written
logic.

**1129 modules · 3825 classes/types · 1287 public functions**

## Modules

### `backend/`

- [`backend/home_feed_cache.dart`](api/app-dart/backend_home_feed_cache_dart.md) — 1 classes/types, 0 functions
- [`backend/preferences.dart`](api/app-dart/backend_preferences_dart.md) — 1 classes/types, 0 functions
- [`backend/preferences_memory_deletes.dart`](api/app-dart/backend_preferences_memory_deletes_dart.md) — 1 classes/types, 0 functions
- [`backend/preferences_quarantine.dart`](api/app-dart/backend_preferences_quarantine_dart.md) — 0 classes/types, 2 functions

### `backend/http/`

- [`backend/http/action_items_api_contract.dart`](api/app-dart/backend_http_action_items_api_contract_dart.md) — 1 classes/types, 0 functions
- [`backend/http/api/account_deletion.dart`](api/app-dart/backend_http_api_account_deletion_dart.md) — 2 classes/types, 1 functions
- [`backend/http/api/action_items.dart`](api/app-dart/backend_http_api_action_items_dart.md) — 1 classes/types, 8 functions
- [`backend/http/api/apps.dart`](api/app-dart/backend_http_api_apps_dart.md) — 1 classes/types, 29 functions
- [`backend/http/api/assistant_voices.dart`](api/app-dart/backend_http_api_assistant_voices_dart.md) — 4 classes/types, 0 functions
- [`backend/http/api/audio.dart`](api/app-dart/backend_http_api_audio_dart.md) — 3 classes/types, 2 functions
- [`backend/http/api/calendar_capture_telemetry.dart`](api/app-dart/backend_http_api_calendar_capture_telemetry_dart.md) — 0 classes/types, 1 functions
- [`backend/http/api/chat_receipts.dart`](api/app-dart/backend_http_api_chat_receipts_dart.md) — 2 classes/types, 0 functions
- [`backend/http/api/chat_sessions.dart`](api/app-dart/backend_http_api_chat_sessions_dart.md) — 1 classes/types, 0 functions
- [`backend/http/api/conversation_open.dart`](api/app-dart/backend_http_api_conversation_open_dart.md) — 4 classes/types, 2 functions
- [`backend/http/api/conversation_page_headers.dart`](api/app-dart/backend_http_api_conversation_page_headers_dart.md) — 1 classes/types, 0 functions
- [`backend/http/api/conversation_tasks.dart`](api/app-dart/backend_http_api_conversation_tasks_dart.md) — 1 classes/types, 2 functions
- [`backend/http/api/conversations.dart`](api/app-dart/backend_http_api_conversations_dart.md) — 20 classes/types, 34 functions
- [`backend/http/api/conversations_v3.dart`](api/app-dart/backend_http_api_conversations_v3_dart.md) — 0 classes/types, 1 functions
- [`backend/http/api/daily_summary_creation.dart`](api/app-dart/backend_http_api_daily_summary_creation_dart.md) — 1 classes/types, 0 functions
- [`backend/http/api/dev_api.dart`](api/app-dart/backend_http_api_dev_api_dart.md) — 1 classes/types, 0 functions
- [`backend/http/api/dream.dart`](api/app-dart/backend_http_api_dream_dart.md) — 0 classes/types, 2 functions
- [`backend/http/api/episodes.dart`](api/app-dart/backend_http_api_episodes_dart.md) — 0 classes/types, 2 functions
- [`backend/http/api/flags.dart`](api/app-dart/backend_http_api_flags_dart.md) — 1 classes/types, 0 functions
- [`backend/http/api/folders.dart`](api/app-dart/backend_http_api_folders_dart.md) — 0 classes/types, 4 functions
- [`backend/http/api/goals.dart`](api/app-dart/backend_http_api_goals_dart.md) — 3 classes/types, 8 functions
- [`backend/http/api/google_calendars.dart`](api/app-dart/backend_http_api_google_calendars_dart.md) — 3 classes/types, 0 functions
- [`backend/http/api/home_feed.dart`](api/app-dart/backend_http_api_home_feed_dart.md) — 3 classes/types, 0 functions
- [`backend/http/api/imports.dart`](api/app-dart/backend_http_api_imports_dart.md) — 4 classes/types, 1 functions
- [`backend/http/api/integrations.dart`](api/app-dart/backend_http_api_integrations_dart.md) — 1 classes/types, 5 functions
- [`backend/http/api/knowledge_graph_api.dart`](api/app-dart/backend_http_api_knowledge_graph_api_dart.md) — 3 classes/types, 2 functions
- [`backend/http/api/mcp_api.dart`](api/app-dart/backend_http_api_mcp_api_dart.md) — 1 classes/types, 0 functions
- [`backend/http/api/memories.dart`](api/app-dart/backend_http_api_memories_dart.md) — 5 classes/types, 6 functions
- [`backend/http/api/messages.dart`](api/app-dart/backend_http_api_messages_dart.md) — 2 classes/types, 8 functions
- [`backend/http/api/messaging_channels.dart`](api/app-dart/backend_http_api_messaging_channels_dart.md) — 1 classes/types, 0 functions
- [`backend/http/api/open_loops.dart`](api/app-dart/backend_http_api_open_loops_dart.md) — 0 classes/types, 1 functions
- [`backend/http/api/payment.dart`](api/app-dart/backend_http_api_payment_dart.md) — 0 classes/types, 6 functions
- [`backend/http/api/payments.dart`](api/app-dart/backend_http_api_payments_dart.md) — 0 classes/types, 7 functions
- [`backend/http/api/pending_work.dart`](api/app-dart/backend_http_api_pending_work_dart.md) — 0 classes/types, 1 functions
- [`backend/http/api/phone_calls.dart`](api/app-dart/backend_http_api_phone_calls_dart.md) — 1 classes/types, 5 functions
- [`backend/http/api/privacy.dart`](api/app-dart/backend_http_api_privacy_dart.md) — 2 classes/types, 0 functions
- [`backend/http/api/recording_speakers.dart`](api/app-dart/backend_http_api_recording_speakers_dart.md) — 3 classes/types, 0 functions
- [`backend/http/api/referrals.dart`](api/app-dart/backend_http_api_referrals_dart.md) — 1 classes/types, 3 functions
- [`backend/http/api/review.dart`](api/app-dart/backend_http_api_review_dart.md) — 0 classes/types, 1 functions
- [`backend/http/api/screen_frames.dart`](api/app-dart/backend_http_api_screen_frames_dart.md) — 2 classes/types, 1 functions
- [`backend/http/api/search.dart`](api/app-dart/backend_http_api_search_dart.md) — 3 classes/types, 1 functions
- [`backend/http/api/speaker_labels.dart`](api/app-dart/backend_http_api_speaker_labels_dart.md) — 1 classes/types, 1 functions
- [`backend/http/api/speaker_tag_prompts.dart`](api/app-dart/backend_http_api_speaker_tag_prompts_dart.md) — 0 classes/types, 2 functions
- [`backend/http/api/speech_profile.dart`](api/app-dart/backend_http_api_speech_profile_dart.md) — 1 classes/types, 6 functions
- [`backend/http/api/sync_job_fetch.dart`](api/app-dart/backend_http_api_sync_job_fetch_dart.md) — 1 classes/types, 0 functions
- [`backend/http/api/sync_upload_refusal.dart`](api/app-dart/backend_http_api_sync_upload_refusal_dart.md) — 1 classes/types, 4 functions
- [`backend/http/api/task_integrations.dart`](api/app-dart/backend_http_api_task_integrations_dart.md) — 1 classes/types, 9 functions
- [`backend/http/api/task_suggestions.dart`](api/app-dart/backend_http_api_task_suggestions_dart.md) — 1 classes/types, 0 functions
- [`backend/http/api/tts.dart`](api/app-dart/backend_http_api_tts_dart.md) — 3 classes/types, 2 functions
- [`backend/http/api/users.dart`](api/app-dart/backend_http_api_users_dart.md) — 8 classes/types, 33 functions
- [`backend/http/api/wrapped.dart`](api/app-dart/backend_http_api_wrapped_dart.md) — 2 classes/types, 3 functions
- [`backend/http/api_edge_throttle_telemetry.dart`](api/app-dart/backend_http_api_edge_throttle_telemetry_dart.md) — 1 classes/types, 0 functions
- [`backend/http/api_fallback.dart`](api/app-dart/backend_http_api_fallback_dart.md) — 3 classes/types, 0 functions
- [`backend/http/api_presentation.dart`](api/app-dart/backend_http_api_presentation_dart.md) — 2 classes/types, 2 functions
- [`backend/http/api_result.dart`](api/app-dart/backend_http_api_result_dart.md) — 6 classes/types, 3 functions
- [`backend/http/budget_choice_api.dart`](api/app-dart/backend_http_budget_choice_api_dart.md) — 1 classes/types, 0 functions
- [`backend/http/clock_skew_detector.dart`](api/app-dart/backend_http_clock_skew_detector_dart.md) — 2 classes/types, 0 functions
- [`backend/http/conversation_api_contract.dart`](api/app-dart/backend_http_conversation_api_contract_dart.md) — 1 classes/types, 0 functions
- [`backend/http/error_detail.dart`](api/app-dart/backend_http_error_detail_dart.md) — 0 classes/types, 1 functions
- [`backend/http/http_pool_manager.dart`](api/app-dart/backend_http_http_pool_manager_dart.md) — 2 classes/types, 0 functions
- [`backend/http/plan_storefront_api.dart`](api/app-dart/backend_http_plan_storefront_api_dart.md) — 1 classes/types, 0 functions
- [`backend/http/read_retry.dart`](api/app-dart/backend_http_read_retry_dart.md) — 1 classes/types, 0 functions
- [`backend/http/shared.dart`](api/app-dart/backend_http_shared_dart.md) — 3 classes/types, 14 functions
- [`backend/http/streaming_error.dart`](api/app-dart/backend_http_streaming_error_dart.md) — 2 classes/types, 1 functions
- [`backend/http/user_data_export.dart`](api/app-dart/backend_http_user_data_export_dart.md) — 0 classes/types, 3 functions

### `backend/schema/`

- [`backend/schema/action_item.dart`](api/app-dart/backend_schema_action_item_dart.md) — 1 classes/types, 0 functions
- [`backend/schema/app.dart`](api/app-dart/backend_schema_app_dart.md) — 15 classes/types, 0 functions
- [`backend/schema/bt_device/bt_device.dart`](api/app-dart/backend_schema_bt_device_bt_device_dart.md) — 5 classes/types, 5 functions
- [`backend/schema/capture_committed_event.dart`](api/app-dart/backend_schema_capture_committed_event_dart.md) — 1 classes/types, 0 functions
- [`backend/schema/capture_group.dart`](api/app-dart/backend_schema_capture_group_dart.md) — 2 classes/types, 0 functions
- [`backend/schema/chat_content_block.dart`](api/app-dart/backend_schema_chat_content_block_dart.md) — 19 classes/types, 7 functions
- [`backend/schema/chat_session.dart`](api/app-dart/backend_schema_chat_session_dart.md) — 1 classes/types, 0 functions
- [`backend/schema/connector_access.dart`](api/app-dart/backend_schema_connector_access_dart.md) — 2 classes/types, 0 functions
- [`backend/schema/conversation.dart`](api/app-dart/backend_schema_conversation_dart.md) — 21 classes/types, 1 functions
- [`backend/schema/conversation_speakers.dart`](api/app-dart/backend_schema_conversation_speakers_dart.md) — 1 classes/types, 0 functions
- [`backend/schema/conversation_v3.dart`](api/app-dart/backend_schema_conversation_v3_dart.md) — 3 classes/types, 0 functions
- [`backend/schema/conversation_v3_wire.dart`](api/app-dart/backend_schema_conversation_v3_wire_dart.md) — 5 classes/types, 1 functions
- [`backend/schema/daily_summary.dart`](api/app-dart/backend_schema_daily_summary_dart.md) — 8 classes/types, 0 functions
- [`backend/schema/device_guide.dart`](api/app-dart/backend_schema_device_guide_dart.md) — 1 classes/types, 0 functions
- [`backend/schema/dream_report.dart`](api/app-dart/backend_schema_dream_report_dart.md) — 7 classes/types, 1 functions
- [`backend/schema/episode.dart`](api/app-dart/backend_schema_episode_dart.md) — 7 classes/types, 0 functions
- [`backend/schema/folder.dart`](api/app-dart/backend_schema_folder_dart.md) — 1 classes/types, 0 functions
- [`backend/schema/gen/action_items_folders_wire.g.dart`](api/app-dart/backend_schema_gen_action_items_folders_wire_g_dart.md) — 22 classes/types, 11 functions
- [`backend/schema/gen/announcements_wire.g.dart`](api/app-dart/backend_schema_gen_announcements_wire_g_dart.md) — 4 classes/types, 11 functions
- [`backend/schema/gen/api_keys_wire.g.dart`](api/app-dart/backend_schema_gen_api_keys_wire_g_dart.md) — 6 classes/types, 11 functions
- [`backend/schema/gen/apps_wire.g.dart`](api/app-dart/backend_schema_gen_apps_wire_g_dart.md) — 35 classes/types, 11 functions
- [`backend/schema/gen/audio_wire.g.dart`](api/app-dart/backend_schema_gen_audio_wire_g_dart.md) — 6 classes/types, 11 functions
- [`backend/schema/gen/budget_choice_wire.g.dart`](api/app-dart/backend_schema_gen_budget_choice_wire_g_dart.md) — 5 classes/types, 11 functions
- [`backend/schema/gen/chat_sessions_wire.g.dart`](api/app-dart/backend_schema_gen_chat_sessions_wire_g_dart.md) — 2 classes/types, 11 functions
- [`backend/schema/gen/conversation_wire.g.dart`](api/app-dart/backend_schema_gen_conversation_wire_g_dart.md) — 53 classes/types, 11 functions
- [`backend/schema/gen/device_speech_wire.g.dart`](api/app-dart/backend_schema_gen_device_speech_wire_g_dart.md) — 8 classes/types, 11 functions
- [`backend/schema/gen/dream_wire.g.dart`](api/app-dart/backend_schema_gen_dream_wire_g_dart.md) — 9 classes/types, 11 functions
- [`backend/schema/gen/entity_pages_wire.g.dart`](api/app-dart/backend_schema_gen_entity_pages_wire_g_dart.md) — 20 classes/types, 11 functions
- [`backend/schema/gen/episodes_wire.g.dart`](api/app-dart/backend_schema_gen_episodes_wire_g_dart.md) — 10 classes/types, 11 functions
- [`backend/schema/gen/flags_wire.g.dart`](api/app-dart/backend_schema_gen_flags_wire_g_dart.md) — 3 classes/types, 11 functions
- [`backend/schema/gen/frame_requests_wire.g.dart`](api/app-dart/backend_schema_gen_frame_requests_wire_g_dart.md) — 7 classes/types, 11 functions
- [`backend/schema/gen/goals_wire.g.dart`](api/app-dart/backend_schema_gen_goals_wire_g_dart.md) — 7 classes/types, 11 functions
- [`backend/schema/gen/home_feed_wire.g.dart`](api/app-dart/backend_schema_gen_home_feed_wire_g_dart.md) — 4 classes/types, 11 functions
- [`backend/schema/gen/imports_integrations_wire.g.dart`](api/app-dart/backend_schema_gen_imports_integrations_wire_g_dart.md) — 9 classes/types, 11 functions
- [`backend/schema/gen/memories_wire.g.dart`](api/app-dart/backend_schema_gen_memories_wire_g_dart.md) — 6 classes/types, 11 functions
- [`backend/schema/gen/messages_wire.g.dart`](api/app-dart/backend_schema_gen_messages_wire_g_dart.md) — 16 classes/types, 11 functions
- [`backend/schema/gen/messaging_wire.g.dart`](api/app-dart/backend_schema_gen_messaging_wire_g_dart.md) — 7 classes/types, 11 functions
- [`backend/schema/gen/misc_wire.g.dart`](api/app-dart/backend_schema_gen_misc_wire_g_dart.md) — 11 classes/types, 11 functions
- [`backend/schema/gen/payments_wire.g.dart`](api/app-dart/backend_schema_gen_payments_wire_g_dart.md) — 20 classes/types, 11 functions
- [`backend/schema/gen/pending_work_wire.g.dart`](api/app-dart/backend_schema_gen_pending_work_wire_g_dart.md) — 11 classes/types, 11 functions
- [`backend/schema/gen/people_wire.g.dart`](api/app-dart/backend_schema_gen_people_wire_g_dart.md) — 5 classes/types, 11 functions
- [`backend/schema/gen/phone_calls_wire.g.dart`](api/app-dart/backend_schema_gen_phone_calls_wire_g_dart.md) — 7 classes/types, 11 functions
- [`backend/schema/gen/privacy_wire.g.dart`](api/app-dart/backend_schema_gen_privacy_wire_g_dart.md) — 7 classes/types, 11 functions
- [`backend/schema/gen/recording_speakers_wire.g.dart`](api/app-dart/backend_schema_gen_recording_speakers_wire_g_dart.md) — 7 classes/types, 11 functions
- [`backend/schema/gen/referrals_wire.g.dart`](api/app-dart/backend_schema_gen_referrals_wire_g_dart.md) — 4 classes/types, 11 functions
- [`backend/schema/gen/review_wire.g.dart`](api/app-dart/backend_schema_gen_review_wire_g_dart.md) — 37 classes/types, 11 functions
- [`backend/schema/gen/screen_activity_wire.g.dart`](api/app-dart/backend_schema_gen_screen_activity_wire_g_dart.md) — 5 classes/types, 11 functions
- [`backend/schema/gen/screen_frames_wire.g.dart`](api/app-dart/backend_schema_gen_screen_frames_wire_g_dart.md) — 5 classes/types, 11 functions
- [`backend/schema/gen/search_wire.g.dart`](api/app-dart/backend_schema_gen_search_wire_g_dart.md) — 9 classes/types, 11 functions
- [`backend/schema/gen/speaker_tag_prompts_wire.g.dart`](api/app-dart/backend_schema_gen_speaker_tag_prompts_wire_g_dart.md) — 14 classes/types, 11 functions
- [`backend/schema/gen/storefront_wire.g.dart`](api/app-dart/backend_schema_gen_storefront_wire_g_dart.md) — 8 classes/types, 11 functions
- [`backend/schema/gen/subscription_usage_wire.g.dart`](api/app-dart/backend_schema_gen_subscription_usage_wire_g_dart.md) — 16 classes/types, 11 functions
- [`backend/schema/gen/task_intelligence_wire.g.dart`](api/app-dart/backend_schema_gen_task_intelligence_wire_g_dart.md) — 65 classes/types, 11 functions
- [`backend/schema/gen/users_wire.g.dart`](api/app-dart/backend_schema_gen_users_wire_g_dart.md) — 37 classes/types, 11 functions
- [`backend/schema/gen/wrapped_task_integrations_wire.g.dart`](api/app-dart/backend_schema_gen_wrapped_task_integrations_wire_g_dart.md) — 12 classes/types, 11 functions
- [`backend/schema/geolocation.dart`](api/app-dart/backend_schema_geolocation_dart.md) — 1 classes/types, 0 functions
- [`backend/schema/home_feed.dart`](api/app-dart/backend_schema_home_feed_dart.md) — 2 classes/types, 0 functions
- [`backend/schema/memory.dart`](api/app-dart/backend_schema_memory_dart.md) — 5 classes/types, 1 functions
- [`backend/schema/memory_review.dart`](api/app-dart/backend_schema_memory_review_dart.md) — 2 classes/types, 0 functions
- [`backend/schema/message.dart`](api/app-dart/backend_schema_message_dart.md) — 11 classes/types, 0 functions
- [`backend/schema/message_event.dart`](api/app-dart/backend_schema_message_event_dart.md) — 18 classes/types, 0 functions
- [`backend/schema/open_loops.dart`](api/app-dart/backend_schema_open_loops_dart.md) — 5 classes/types, 0 functions
- [`backend/schema/pending_work.dart`](api/app-dart/backend_schema_pending_work_dart.md) — 6 classes/types, 1 functions
- [`backend/schema/person.dart`](api/app-dart/backend_schema_person_dart.md) — 1 classes/types, 1 functions
- [`backend/schema/phone_call.dart`](api/app-dart/backend_schema_phone_call_dart.md) — 4 classes/types, 0 functions
- [`backend/schema/recording_speakers.dart`](api/app-dart/backend_schema_recording_speakers_dart.md) — 2 classes/types, 1 functions
- [`backend/schema/review.dart`](api/app-dart/backend_schema_review_dart.md) — 29 classes/types, 3 functions
- [`backend/schema/structured.dart`](api/app-dart/backend_schema_structured_dart.md) — 4 classes/types, 0 functions
- [`backend/schema/transcript_segment.dart`](api/app-dart/backend_schema_transcript_segment_dart.md) — 1 classes/types, 0 functions

### `coordinators/`

- [`coordinators/provider_capture_external_actions.dart`](api/app-dart/coordinators_provider_capture_external_actions_dart.md) — 1 classes/types, 0 functions

### `core/`

- [`core/app_shell.dart`](api/app-dart/core_app_shell_dart.md) — 2 classes/types, 0 functions

### `env/`

- [`env/backend_url_override.dart`](api/app-dart/env_backend_url_override_dart.md) — 1 classes/types, 0 functions
- [`env/dev_env.dart`](api/app-dart/env_dev_env_dart.md) — 1 classes/types, 0 functions
- [`env/env.dart`](api/app-dart/env_env_dart.md) — 2 classes/types, 0 functions
- [`env/environment_profile.dart`](api/app-dart/env_environment_profile_dart.md) — 1 classes/types, 0 functions
- [`env/physical_qualification.dart`](api/app-dart/env_physical_qualification_dart.md) — 2 classes/types, 0 functions
- [`env/prod_env.dart`](api/app-dart/env_prod_env_dart.md) — 1 classes/types, 0 functions

### `firebase_options_local.dart/`

- [`firebase_options_local.dart`](api/app-dart/firebase_options_local_dart.md) — 1 classes/types, 0 functions

### `flavors.dart/`

- [`flavors.dart`](api/app-dart/flavors_dart.md) — 2 classes/types, 0 functions

### `main.dart/`

- [`main.dart`](api/app-dart/main_dart.md) — 3 classes/types, 5 functions

### `mobile/`

- [`mobile/mobile_app.dart`](api/app-dart/mobile_mobile_app_dart.md) — 4 classes/types, 0 functions

### `models/`

- [`models/announcement.dart`](api/app-dart/models_announcement_dart.md) — 11 classes/types, 3 functions
- [`models/audio_route.dart`](api/app-dart/models_audio_route_dart.md) — 2 classes/types, 0 functions
- [`models/chat_evidence_reference.dart`](api/app-dart/models_chat_evidence_reference_dart.md) — 4 classes/types, 0 functions
- [`models/custom_stt_config.dart`](api/app-dart/models_custom_stt_config_dart.md) — 1 classes/types, 0 functions
- [`models/local_recording.dart`](api/app-dart/models_local_recording_dart.md) — 2 classes/types, 0 functions
- [`models/plan_storefront.dart`](api/app-dart/models_plan_storefront_dart.md) — 7 classes/types, 9 functions
- [`models/playback_state.dart`](api/app-dart/models_playback_state_dart.md) — 1 classes/types, 0 functions
- [`models/stt_provider.dart`](api/app-dart/models_stt_provider_dart.md) — 4 classes/types, 0 functions
- [`models/stt_response_schema.dart`](api/app-dart/models_stt_response_schema_dart.md) — 3 classes/types, 0 functions
- [`models/stt_result.dart`](api/app-dart/models_stt_result_dart.md) — 2 classes/types, 7 functions
- [`models/subscription.dart`](api/app-dart/models_subscription_dart.md) — 13 classes/types, 1 functions
- [`models/sync_state.dart`](api/app-dart/models_sync_state_dart.md) — 4 classes/types, 0 functions
- [`models/transcription_allowance.dart`](api/app-dart/models_transcription_allowance_dart.md) — 1 classes/types, 0 functions
- [`models/user_usage.dart`](api/app-dart/models_user_usage_dart.md) — 3 classes/types, 0 functions
- [`models/voice_question_result.dart`](api/app-dart/models_voice_question_result_dart.md) — 2 classes/types, 0 functions

### `pages/action_items/`

- [`pages/action_items/action_items_page.dart`](api/app-dart/pages_action_items_action_items_page_dart.md) — 5 classes/types, 0 functions
- [`pages/action_items/day_tasks_page.dart`](api/app-dart/pages_action_items_day_tasks_page_dart.md) — 2 classes/types, 0 functions
- [`pages/action_items/project_task_sections.dart`](api/app-dart/pages_action_items_project_task_sections_dart.md) — 1 classes/types, 0 functions
- [`pages/action_items/services/action_item_export_service.dart`](api/app-dart/pages_action_items_services_action_item_export_service_dart.md) — 2 classes/types, 0 functions
- [`pages/action_items/task_categorization.dart`](api/app-dart/pages_action_items_task_categorization_dart.md) — 2 classes/types, 0 functions
- [`pages/action_items/task_delete_undo.dart`](api/app-dart/pages_action_items_task_delete_undo_dart.md) — 0 classes/types, 1 functions
- [`pages/action_items/widgets/accept_shared_tasks_sheet.dart`](api/app-dart/pages_action_items_widgets_accept_shared_tasks_sheet_dart.md) — 2 classes/types, 0 functions
- [`pages/action_items/widgets/action_item_form_sheet.dart`](api/app-dart/pages_action_items_widgets_action_item_form_sheet_dart.md) — 4 classes/types, 0 functions
- [`pages/action_items/widgets/action_item_shimmer_widget.dart`](api/app-dart/pages_action_items_widgets_action_item_shimmer_widget_dart.md) — 2 classes/types, 0 functions
- [`pages/action_items/widgets/goal_form_sheet.dart`](api/app-dart/pages_action_items_widgets_goal_form_sheet_dart.md) — 2 classes/types, 0 functions
- [`pages/action_items/widgets/task_row_parts.dart`](api/app-dart/pages_action_items_widgets_task_row_parts_dart.md) — 3 classes/types, 0 functions
- [`pages/action_items/widgets/task_selection_action_bar.dart`](api/app-dart/pages_action_items_widgets_task_selection_action_bar_dart.md) — 2 classes/types, 0 functions
- [`pages/action_items/widgets/task_suggestions_section.dart`](api/app-dart/pages_action_items_widgets_task_suggestions_section_dart.md) — 1 classes/types, 0 functions

### `pages/activity/`

- [`pages/activity/activity_bell_button.dart`](api/app-dart/pages_activity_activity_bell_button_dart.md) — 1 classes/types, 0 functions
- [`pages/activity/activity_page.dart`](api/app-dart/pages_activity_activity_page_dart.md) — 7 classes/types, 0 functions
- [`pages/activity/activity_seen.dart`](api/app-dart/pages_activity_activity_seen_dart.md) — 1 classes/types, 0 functions
- [`pages/activity/needs_attention_section.dart`](api/app-dart/pages_activity_needs_attention_section_dart.md) — 5 classes/types, 0 functions
- [`pages/activity/past_processing_section.dart`](api/app-dart/pages_activity_past_processing_section_dart.md) — 1 classes/types, 0 functions

### `pages/announcements/`

- [`pages/announcements/announcement_dialog.dart`](api/app-dart/pages_announcements_announcement_dialog_dart.md) — 5 classes/types, 1 functions
- [`pages/announcements/changelog_sheet.dart`](api/app-dart/pages_announcements_changelog_sheet_dart.md) — 2 classes/types, 0 functions
- [`pages/announcements/feature_screen.dart`](api/app-dart/pages_announcements_feature_screen_dart.md) — 2 classes/types, 0 functions

### `pages/apps/`

- [`pages/apps/add_app.dart`](api/app-dart/pages_apps_add_app_dart.md) — 2 classes/types, 0 functions
- [`pages/apps/add_mcp_server_page.dart`](api/app-dart/pages_apps_add_mcp_server_page_dart.md) — 4 classes/types, 0 functions
- [`pages/apps/app_detail/app_detail.dart`](api/app-dart/pages_apps_app_detail_app_detail_dart.md) — 2 classes/types, 0 functions
- [`pages/apps/app_detail/app_detail_config.dart`](api/app-dart/pages_apps_app_detail_app_detail_config_dart.md) — 0 classes/types, 2 functions
- [`pages/apps/app_detail/app_setup_owner.dart`](api/app-dart/pages_apps_app_detail_app_setup_owner_dart.md) — 1 classes/types, 0 functions
- [`pages/apps/app_detail/app_summary.dart`](api/app-dart/pages_apps_app_detail_app_summary_dart.md) — 1 classes/types, 0 functions
- [`pages/apps/app_detail/reviews_list_page.dart`](api/app-dart/pages_apps_app_detail_reviews_list_page_dart.md) — 2 classes/types, 0 functions
- [`pages/apps/app_detail/reviews_section.dart`](api/app-dart/pages_apps_app_detail_reviews_section_dart.md) — 3 classes/types, 0 functions
- [`pages/apps/app_detail/widgets/app_permissions_card.dart`](api/app-dart/pages_apps_app_detail_widgets_app_permissions_card_dart.md) — 6 classes/types, 0 functions
- [`pages/apps/app_detail/widgets/app_preview_gallery.dart`](api/app-dart/pages_apps_app_detail_widgets_app_preview_gallery_dart.md) — 2 classes/types, 0 functions
- [`pages/apps/app_detail/widgets/app_setup_steps.dart`](api/app-dart/pages_apps_app_detail_widgets_app_setup_steps_dart.md) — 1 classes/types, 0 functions
- [`pages/apps/app_detail/widgets/capabilities_card.dart`](api/app-dart/pages_apps_app_detail_widgets_capabilities_card_dart.md) — 1 classes/types, 0 functions
- [`pages/apps/app_detail/widgets/info_card_widget.dart`](api/app-dart/pages_apps_app_detail_widgets_info_card_widget_dart.md) — 1 classes/types, 0 functions
- [`pages/apps/app_detail/widgets/review_avatar.dart`](api/app-dart/pages_apps_app_detail_widgets_review_avatar_dart.md) — 1 classes/types, 0 functions
- [`pages/apps/app_home_web_page.dart`](api/app-dart/pages_apps_app_home_web_page_dart.md) — 1 classes/types, 0 functions
- [`pages/apps/explore_install_page.dart`](api/app-dart/pages_apps_explore_install_page_dart.md) — 2 classes/types, 1 functions
- [`pages/apps/list_item.dart`](api/app-dart/pages_apps_list_item_dart.md) — 1 classes/types, 0 functions
- [`pages/apps/markdown_viewer.dart`](api/app-dart/pages_apps_markdown_viewer_dart.md) — 2 classes/types, 0 functions
- [`pages/apps/page.dart`](api/app-dart/pages_apps_page_dart.md) — 3 classes/types, 0 functions
- [`pages/apps/providers/add_app_provider.dart`](api/app-dart/pages_apps_providers_add_app_provider_dart.md) — 1 classes/types, 0 functions
- [`pages/apps/update_app.dart`](api/app-dart/pages_apps_update_app_dart.md) — 2 classes/types, 0 functions
- [`pages/apps/widgets/action_fields_widget.dart`](api/app-dart/pages_apps_widgets_action_fields_widget_dart.md) — 1 classes/types, 0 functions
- [`pages/apps/widgets/ai_app_generator_banner.dart`](api/app-dart/pages_apps_widgets_ai_app_generator_banner_dart.md) — 1 classes/types, 0 functions
- [`pages/apps/widgets/api_keys_widget.dart`](api/app-dart/pages_apps_widgets_api_keys_widget_dart.md) — 2 classes/types, 0 functions
- [`pages/apps/widgets/app_actions.dart`](api/app-dart/pages_apps_widgets_app_actions_dart.md) — 2 classes/types, 2 functions
- [`pages/apps/widgets/app_form_fields.dart`](api/app-dart/pages_apps_widgets_app_form_fields_dart.md) — 7 classes/types, 2 functions
- [`pages/apps/widgets/app_metadata_widget.dart`](api/app-dart/pages_apps_widgets_app_metadata_widget_dart.md) — 1 classes/types, 0 functions
- [`pages/apps/widgets/capabilities_chips_widget.dart`](api/app-dart/pages_apps_widgets_capabilities_chips_widget_dart.md) — 1 classes/types, 0 functions
- [`pages/apps/widgets/capability_apps_page.dart`](api/app-dart/pages_apps_widgets_capability_apps_page_dart.md) — 2 classes/types, 0 functions
- [`pages/apps/widgets/capability_category_section.dart`](api/app-dart/pages_apps_widgets_capability_category_section_dart.md) — 2 classes/types, 0 functions
- [`pages/apps/widgets/category_apps_page.dart`](api/app-dart/pages_apps_widgets_category_apps_page_dart.md) — 2 classes/types, 0 functions
- [`pages/apps/widgets/category_section.dart`](api/app-dart/pages_apps_widgets_category_section_dart.md) — 2 classes/types, 0 functions
- [`pages/apps/widgets/external_trigger_fields_widget.dart`](api/app-dart/pages_apps_widgets_external_trigger_fields_widget_dart.md) — 1 classes/types, 0 functions
- [`pages/apps/widgets/filter_sheet.dart`](api/app-dart/pages_apps_widgets_filter_sheet_dart.md) — 1 classes/types, 0 functions
- [`pages/apps/widgets/notification_scopes_chips_widget.dart`](api/app-dart/pages_apps_widgets_notification_scopes_chips_widget_dart.md) — 1 classes/types, 0 functions
- [`pages/apps/widgets/omi_external_browser_page.dart`](api/app-dart/pages_apps_widgets_omi_external_browser_page_dart.md) — 2 classes/types, 0 functions
- [`pages/apps/widgets/omi_web_page.dart`](api/app-dart/pages_apps_widgets_omi_web_page_dart.md) — 2 classes/types, 0 functions
- [`pages/apps/widgets/payment_details_widget.dart`](api/app-dart/pages_apps_widgets_payment_details_widget_dart.md) — 1 classes/types, 0 functions
- [`pages/apps/widgets/popular_apps_section.dart`](api/app-dart/pages_apps_widgets_popular_apps_section_dart.md) — 2 classes/types, 0 functions
- [`pages/apps/widgets/prompt_text_field.dart`](api/app-dart/pages_apps_widgets_prompt_text_field_dart.md) — 1 classes/types, 0 functions
- [`pages/apps/widgets/search_loading_sliver.dart`](api/app-dart/pages_apps_widgets_search_loading_sliver_dart.md) — 3 classes/types, 0 functions
- [`pages/apps/widgets/show_app_options_sheet.dart`](api/app-dart/pages_apps_widgets_show_app_options_sheet_dart.md) — 1 classes/types, 1 functions

### `pages/capture/`

- [`pages/capture/connect.dart`](api/app-dart/pages_capture_connect_dart.md) — 2 classes/types, 0 functions
- [`pages/capture/widgets/widgets.dart`](api/app-dart/pages_capture_widgets_widgets_dart.md) — 4 classes/types, 3 functions

### `pages/chat/`

- [`pages/chat/chat_route.dart`](api/app-dart/pages_chat_chat_route_dart.md) — 2 classes/types, 0 functions
- [`pages/chat/chat_scroll_policy.dart`](api/app-dart/pages_chat_chat_scroll_policy_dart.md) — 2 classes/types, 0 functions
- [`pages/chat/page.dart`](api/app-dart/pages_chat_page_dart.md) — 9 classes/types, 1 functions
- [`pages/chat/widgets/ai_message.dart`](api/app-dart/pages_chat_widgets_ai_message_dart.md) — 16 classes/types, 5 functions
- [`pages/chat/widgets/chart_message_widget.dart`](api/app-dart/pages_chat_widgets_chart_message_widget_dart.md) — 1 classes/types, 0 functions
- [`pages/chat/widgets/chat_apps_drawer.dart`](api/app-dart/pages_chat_widgets_chat_apps_drawer_dart.md) — 4 classes/types, 0 functions
- [`pages/chat/widgets/chat_budget_pause.dart`](api/app-dart/pages_chat_widgets_chat_budget_pause_dart.md) — 3 classes/types, 0 functions
- [`pages/chat/widgets/chat_chrome.dart`](api/app-dart/pages_chat_widgets_chat_chrome_dart.md) — 4 classes/types, 0 functions
- [`pages/chat/widgets/chat_composer_parts.dart`](api/app-dart/pages_chat_widgets_chat_composer_parts_dart.md) — 5 classes/types, 0 functions
- [`pages/chat/widgets/chat_entrance.dart`](api/app-dart/pages_chat_widgets_chat_entrance_dart.md) — 5 classes/types, 1 functions
- [`pages/chat/widgets/chat_followup_chip.dart`](api/app-dart/pages_chat_widgets_chat_followup_chip_dart.md) — 1 classes/types, 0 functions
- [`pages/chat/widgets/chat_starters.dart`](api/app-dart/pages_chat_widgets_chat_starters_dart.md) — 3 classes/types, 1 functions
- [`pages/chat/widgets/content_blocks/agent_run_blocks.dart`](api/app-dart/pages_chat_widgets_content_blocks_agent_run_blocks_dart.md) — 3 classes/types, 0 functions
- [`pages/chat/widgets/content_blocks/chat_block_chrome.dart`](api/app-dart/pages_chat_widgets_content_blocks_chat_block_chrome_dart.md) — 5 classes/types, 0 functions
- [`pages/chat/widgets/content_blocks/chat_content_block_list.dart`](api/app-dart/pages_chat_widgets_content_blocks_chat_content_block_list_dart.md) — 2 classes/types, 0 functions
- [`pages/chat/widgets/content_blocks/conversation_link_blocks.dart`](api/app-dart/pages_chat_widgets_content_blocks_conversation_link_blocks_dart.md) — 4 classes/types, 0 functions
- [`pages/chat/widgets/content_blocks/discovery_card_block.dart`](api/app-dart/pages_chat_widgets_content_blocks_discovery_card_block_dart.md) — 2 classes/types, 0 functions
- [`pages/chat/widgets/content_blocks/edit_receipt_block.dart`](api/app-dart/pages_chat_widgets_content_blocks_edit_receipt_block_dart.md) — 2 classes/types, 0 functions
- [`pages/chat/widgets/content_blocks/goal_link_block.dart`](api/app-dart/pages_chat_widgets_content_blocks_goal_link_block_dart.md) — 1 classes/types, 0 functions
- [`pages/chat/widgets/content_blocks/memory_link_block.dart`](api/app-dart/pages_chat_widgets_content_blocks_memory_link_block_dart.md) — 2 classes/types, 0 functions
- [`pages/chat/widgets/content_blocks/question_card_block.dart`](api/app-dart/pages_chat_widgets_content_blocks_question_card_block_dart.md) — 1 classes/types, 0 functions
- [`pages/chat/widgets/content_blocks/task_card_block.dart`](api/app-dart/pages_chat_widgets_content_blocks_task_card_block_dart.md) — 2 classes/types, 0 functions
- [`pages/chat/widgets/files_handler_widget.dart`](api/app-dart/pages_chat_widgets_files_handler_widget_dart.md) — 1 classes/types, 0 functions
- [`pages/chat/widgets/jump_to_latest_button.dart`](api/app-dart/pages_chat_widgets_jump_to_latest_button_dart.md) — 1 classes/types, 0 functions
- [`pages/chat/widgets/message_action_bar.dart`](api/app-dart/pages_chat_widgets_message_action_bar_dart.md) — 5 classes/types, 0 functions
- [`pages/chat/widgets/typing_indicator.dart`](api/app-dart/pages_chat_widgets_typing_indicator_dart.md) — 2 classes/types, 0 functions
- [`pages/chat/widgets/user_message.dart`](api/app-dart/pages_chat_widgets_user_message_dart.md) — 1 classes/types, 0 functions
- [`pages/chat/widgets/voice_recorder_widget.dart`](api/app-dart/pages_chat_widgets_voice_recorder_widget_dart.md) — 3 classes/types, 0 functions

### `pages/conversation_capturing/`

- [`pages/conversation_capturing/capture_recovery_status.dart`](api/app-dart/pages_conversation_capturing_capture_recovery_status_dart.md) — 2 classes/types, 0 functions
- [`pages/conversation_capturing/capture_state_header.dart`](api/app-dart/pages_conversation_capturing_capture_state_header_dart.md) — 1 classes/types, 0 functions
- [`pages/conversation_capturing/widgets/speaker_suggestion_chip.dart`](api/app-dart/pages_conversation_capturing_widgets_speaker_suggestion_chip_dart.md) — 2 classes/types, 0 functions

### `pages/conversation_detail/`

- [`pages/conversation_detail/capture_group_separation.dart`](api/app-dart/pages_conversation_detail_capture_group_separation_dart.md) — 2 classes/types, 0 functions
- [`pages/conversation_detail/conversation_detail_meta.dart`](api/app-dart/pages_conversation_detail_conversation_detail_meta_dart.md) — 0 classes/types, 1 functions
- [`pages/conversation_detail/conversation_detail_provider.dart`](api/app-dart/pages_conversation_detail_conversation_detail_provider_dart.md) — 2 classes/types, 0 functions
- [`pages/conversation_detail/conversation_live_guard.dart`](api/app-dart/pages_conversation_detail_conversation_live_guard_dart.md) — 0 classes/types, 1 functions
- [`pages/conversation_detail/conversation_recording_speakers.dart`](api/app-dart/pages_conversation_detail_conversation_recording_speakers_dart.md) — 1 classes/types, 0 functions
- [`pages/conversation_detail/conversation_speaker_restore.dart`](api/app-dart/pages_conversation_detail_conversation_speaker_restore_dart.md) — 1 classes/types, 0 functions
- [`pages/conversation_detail/conversation_summary_generation.dart`](api/app-dart/pages_conversation_detail_conversation_summary_generation_dart.md) — 4 classes/types, 3 functions
- [`pages/conversation_detail/conversation_summary_selection.dart`](api/app-dart/pages_conversation_detail_conversation_summary_selection_dart.md) — 2 classes/types, 0 functions
- [`pages/conversation_detail/live_conversation_refresher.dart`](api/app-dart/pages_conversation_detail_live_conversation_refresher_dart.md) — 1 classes/types, 0 functions
- [`pages/conversation_detail/maps_util.dart`](api/app-dart/pages_conversation_detail_maps_util_dart.md) — 1 classes/types, 0 functions
- [`pages/conversation_detail/page.dart`](api/app-dart/pages_conversation_detail_page_dart.md) — 2 classes/types, 48 functions
- [`pages/conversation_detail/share.dart`](api/app-dart/pages_conversation_detail_share_dart.md) — 0 classes/types, 1 functions
- [`pages/conversation_detail/share_flow.dart`](api/app-dart/pages_conversation_detail_share_flow_dart.md) — 1 classes/types, 2 functions
- [`pages/conversation_detail/test_prompts.dart`](api/app-dart/pages_conversation_detail_test_prompts_dart.md) — 2 classes/types, 0 functions
- [`pages/conversation_detail/widgets.dart`](api/app-dart/pages_conversation_detail_widgets_dart.md) — 11 classes/types, 1 functions
- [`pages/conversation_detail/widgets/ask_agent_sheet.dart`](api/app-dart/pages_conversation_detail_widgets_ask_agent_sheet_dart.md) — 2 classes/types, 0 functions
- [`pages/conversation_detail/widgets/audio_download_progress_sheet.dart`](api/app-dart/pages_conversation_detail_widgets_audio_download_progress_sheet_dart.md) — 3 classes/types, 0 functions
- [`pages/conversation_detail/widgets/calendar_event_sheets.dart`](api/app-dart/pages_conversation_detail_widgets_calendar_event_sheets_dart.md) — 5 classes/types, 3 functions
- [`pages/conversation_detail/widgets/capture_recordings.dart`](api/app-dart/pages_conversation_detail_widgets_capture_recordings_dart.md) — 2 classes/types, 3 functions
- [`pages/conversation_detail/widgets/conversation_action_items_section.dart`](api/app-dart/pages_conversation_detail_widgets_conversation_action_items_section_dart.md) — 6 classes/types, 1 functions
- [`pages/conversation_detail/widgets/conversation_activity_strip.dart`](api/app-dart/pages_conversation_detail_widgets_conversation_activity_strip_dart.md) — 2 classes/types, 0 functions
- [`pages/conversation_detail/widgets/conversation_detail_chip.dart`](api/app-dart/pages_conversation_detail_widgets_conversation_detail_chip_dart.md) — 1 classes/types, 0 functions
- [`pages/conversation_detail/widgets/conversation_detail_header.dart`](api/app-dart/pages_conversation_detail_widgets_conversation_detail_header_dart.md) — 3 classes/types, 3 functions
- [`pages/conversation_detail/widgets/conversation_detail_tabs.dart`](api/app-dart/pages_conversation_detail_widgets_conversation_detail_tabs_dart.md) — 2 classes/types, 0 functions
- [`pages/conversation_detail/widgets/conversation_entity_chips.dart`](api/app-dart/pages_conversation_detail_widgets_conversation_entity_chips_dart.md) — 2 classes/types, 0 functions
- [`pages/conversation_detail/widgets/conversation_markdown_widget.dart`](api/app-dart/pages_conversation_detail_widgets_conversation_markdown_widget_dart.md) — 7 classes/types, 1 functions
- [`pages/conversation_detail/widgets/conversation_screenshots_section.dart`](api/app-dart/pages_conversation_detail_widgets_conversation_screenshots_section_dart.md) — 3 classes/types, 1 functions
- [`pages/conversation_detail/widgets/conversation_section_sources.dart`](api/app-dart/pages_conversation_detail_widgets_conversation_section_sources_dart.md) — 2 classes/types, 0 functions
- [`pages/conversation_detail/widgets/create_template_bottom_sheet.dart`](api/app-dart/pages_conversation_detail_widgets_create_template_bottom_sheet_dart.md) — 2 classes/types, 0 functions
- [`pages/conversation_detail/widgets/detail_search_bar.dart`](api/app-dart/pages_conversation_detail_widgets_detail_search_bar_dart.md) — 1 classes/types, 0 functions
- [`pages/conversation_detail/widgets/earlier_voice_matches_sheet.dart`](api/app-dart/pages_conversation_detail_widgets_earlier_voice_matches_sheet_dart.md) — 3 classes/types, 0 functions
- [`pages/conversation_detail/widgets/edit_segment_sheet.dart`](api/app-dart/pages_conversation_detail_widgets_edit_segment_sheet_dart.md) — 2 classes/types, 0 functions
- [`pages/conversation_detail/widgets/feedback_prompt_policy.dart`](api/app-dart/pages_conversation_detail_widgets_feedback_prompt_policy_dart.md) — 2 classes/types, 0 functions
- [`pages/conversation_detail/widgets/feedback_sheet.dart`](api/app-dart/pages_conversation_detail_widgets_feedback_sheet_dart.md) — 2 classes/types, 2 functions
- [`pages/conversation_detail/widgets/live_summary_section.dart`](api/app-dart/pages_conversation_detail_widgets_live_summary_section_dart.md) — 5 classes/types, 0 functions
- [`pages/conversation_detail/widgets/name_speaker_sheet.dart`](api/app-dart/pages_conversation_detail_widgets_name_speaker_sheet_dart.md) — 2 classes/types, 1 functions
- [`pages/conversation_detail/widgets/note_sections_sliver.dart`](api/app-dart/pages_conversation_detail_widgets_note_sections_sliver_dart.md) — 1 classes/types, 0 functions
- [`pages/conversation_detail/widgets/share_to_contacts_sheet.dart`](api/app-dart/pages_conversation_detail_widgets_share_to_contacts_sheet_dart.md) — 3 classes/types, 1 functions
- [`pages/conversation_detail/widgets/speaker_labeling_session_bar.dart`](api/app-dart/pages_conversation_detail_widgets_speaker_labeling_session_bar_dart.md) — 1 classes/types, 0 functions
- [`pages/conversation_detail/widgets/speaker_quick_picker.dart`](api/app-dart/pages_conversation_detail_widgets_speaker_quick_picker_dart.md) — 2 classes/types, 0 functions
- [`pages/conversation_detail/widgets/speaker_summary_action.dart`](api/app-dart/pages_conversation_detail_widgets_speaker_summary_action_dart.md) — 1 classes/types, 0 functions
- [`pages/conversation_detail/widgets/speaker_tag_outcome.dart`](api/app-dart/pages_conversation_detail_widgets_speaker_tag_outcome_dart.md) — 4 classes/types, 0 functions
- [`pages/conversation_detail/widgets/summarized_apps_sheet.dart`](api/app-dart/pages_conversation_detail_widgets_summarized_apps_sheet_dart.md) — 7 classes/types, 3 functions
- [`pages/conversation_detail/widgets/summary_generation.dart`](api/app-dart/pages_conversation_detail_widgets_summary_generation_dart.md) — 7 classes/types, 3 functions
- [`pages/conversation_detail/widgets/summary_tab.dart`](api/app-dart/pages_conversation_detail_widgets_summary_tab_dart.md) — 6 classes/types, 0 functions
- [`pages/conversation_detail/widgets/summary_task_recovery.dart`](api/app-dart/pages_conversation_detail_widgets_summary_task_recovery_dart.md) — 2 classes/types, 0 functions
- [`pages/conversation_detail/widgets/summary_template_sheet.dart`](api/app-dart/pages_conversation_detail_widgets_summary_template_sheet_dart.md) — 10 classes/types, 1 functions
- [`pages/conversation_detail/widgets/template_creation_outcome.dart`](api/app-dart/pages_conversation_detail_widgets_template_creation_outcome_dart.md) — 1 classes/types, 1 functions
- [`pages/conversation_detail/widgets/transcript_tab.dart`](api/app-dart/pages_conversation_detail_widgets_transcript_tab_dart.md) — 5 classes/types, 0 functions

### `pages/conversations/`

- [`pages/conversations/auto_sync_page.dart`](api/app-dart/pages_conversations_auto_sync_page_dart.md) — 8 classes/types, 1 functions
- [`pages/conversations/capture_state_labels.dart`](api/app-dart/pages_conversations_capture_state_labels_dart.md) — 3 classes/types, 0 functions
- [`pages/conversations/conversation_actions.dart`](api/app-dart/pages_conversations_conversation_actions_dart.md) — 1 classes/types, 9 functions
- [`pages/conversations/conversation_map_page.dart`](api/app-dart/pages_conversations_conversation_map_page_dart.md) — 2 classes/types, 1 functions
- [`pages/conversations/conversations_page.dart`](api/app-dart/pages_conversations_conversations_page_dart.md) — 2 classes/types, 26 functions
- [`pages/conversations/conversations_processing_rows.dart`](api/app-dart/pages_conversations_conversations_processing_rows_dart.md) — 0 classes/types, 1 functions
- [`pages/conversations/conversations_with_tasks_page.dart`](api/app-dart/pages_conversations_conversations_with_tasks_page_dart.md) — 2 classes/types, 0 functions
- [`pages/conversations/daily_recaps_page.dart`](api/app-dart/pages_conversations_daily_recaps_page_dart.md) — 2 classes/types, 0 functions
- [`pages/conversations/day_conversations_page.dart`](api/app-dart/pages_conversations_day_conversations_page_dart.md) — 2 classes/types, 0 functions
- [`pages/conversations/home_rows.dart`](api/app-dart/pages_conversations_home_rows_dart.md) — 3 classes/types, 4 functions
- [`pages/conversations/home_rows_health.dart`](api/app-dart/pages_conversations_home_rows_health_dart.md) — 1 classes/types, 0 functions
- [`pages/conversations/live_episode_visibility.dart`](api/app-dart/pages_conversations_live_episode_visibility_dart.md) — 0 classes/types, 2 functions
- [`pages/conversations/local_storage_page.dart`](api/app-dart/pages_conversations_local_storage_page_dart.md) — 2 classes/types, 0 functions
- [`pages/conversations/on_the_way_page.dart`](api/app-dart/pages_conversations_on_the_way_page_dart.md) — 7 classes/types, 2 functions
- [`pages/conversations/private_cloud_sync_page.dart`](api/app-dart/pages_conversations_private_cloud_sync_page_dart.md) — 2 classes/types, 0 functions
- [`pages/conversations/recording_blocks.dart`](api/app-dart/pages_conversations_recording_blocks_dart.md) — 2 classes/types, 1 functions
- [`pages/conversations/recording_detail/recording_detail_sheet.dart`](api/app-dart/pages_conversations_recording_detail_recording_detail_sheet_dart.md) — 2 classes/types, 1 functions
- [`pages/conversations/sync_cooldown_copy.dart`](api/app-dart/pages_conversations_sync_cooldown_copy_dart.md) — 0 classes/types, 1 functions
- [`pages/conversations/sync_page.dart`](api/app-dart/pages_conversations_sync_page_dart.md) — 9 classes/types, 1 functions
- [`pages/conversations/synced_conversations_page.dart`](api/app-dart/pages_conversations_synced_conversations_page_dart.md) — 2 classes/types, 0 functions
- [`pages/conversations/wal_item_detail/wal_item_detail_page.dart`](api/app-dart/pages_conversations_wal_item_detail_wal_item_detail_page_dart.md) — 2 classes/types, 0 functions
- [`pages/conversations/widgets/capture_continuity_dogfood_banner.dart`](api/app-dart/pages_conversations_widgets_capture_continuity_dogfood_banner_dart.md) — 1 classes/types, 0 functions
- [`pages/conversations/widgets/conversation_list_item.dart`](api/app-dart/pages_conversations_widgets_conversation_list_item_dart.md) — 8 classes/types, 4 functions
- [`pages/conversations/widgets/conversation_state_tile.dart`](api/app-dart/pages_conversations_widgets_conversation_state_tile_dart.md) — 4 classes/types, 0 functions
- [`pages/conversations/widgets/conversations_group_widget.dart`](api/app-dart/pages_conversations_widgets_conversations_group_widget_dart.md) — 1 classes/types, 0 functions
- [`pages/conversations/widgets/create_folder_sheet.dart`](api/app-dart/pages_conversations_widgets_create_folder_sheet_dart.md) — 2 classes/types, 0 functions
- [`pages/conversations/widgets/daily_recap_recovery_action.dart`](api/app-dart/pages_conversations_widgets_daily_recap_recovery_action_dart.md) — 2 classes/types, 0 functions
- [`pages/conversations/widgets/daily_summaries_list.dart`](api/app-dart/pages_conversations_widgets_daily_summaries_list_dart.md) — 2 classes/types, 2 functions
- [`pages/conversations/widgets/date_list_item.dart`](api/app-dart/pages_conversations_widgets_date_list_item_dart.md) — 1 classes/types, 0 functions
- [`pages/conversations/widgets/day_summary_link.dart`](api/app-dart/pages_conversations_widgets_day_summary_link_dart.md) — 2 classes/types, 1 functions
- [`pages/conversations/widgets/device_download_meter.dart`](api/app-dart/pages_conversations_widgets_device_download_meter_dart.md) — 1 classes/types, 0 functions
- [`pages/conversations/widgets/device_storage_card.dart`](api/app-dart/pages_conversations_widgets_device_storage_card_dart.md) — 1 classes/types, 0 functions
- [`pages/conversations/widgets/empty_conversations.dart`](api/app-dart/pages_conversations_widgets_empty_conversations_dart.md) — 2 classes/types, 0 functions
- [`pages/conversations/widgets/folder_options_sheet.dart`](api/app-dart/pages_conversations_widgets_folder_options_sheet_dart.md) — 3 classes/types, 1 functions
- [`pages/conversations/widgets/goals_widget.dart`](api/app-dart/pages_conversations_widgets_goals_widget_dart.md) — 2 classes/types, 1 functions
- [`pages/conversations/widgets/live_capture_card.dart`](api/app-dart/pages_conversations_widgets_live_capture_card_dart.md) — 1 classes/types, 0 functions
- [`pages/conversations/widgets/live_conversation_end_button.dart`](api/app-dart/pages_conversations_widgets_live_conversation_end_button_dart.md) — 2 classes/types, 0 functions
- [`pages/conversations/widgets/merge_action_bar.dart`](api/app-dart/pages_conversations_widgets_merge_action_bar_dart.md) — 2 classes/types, 0 functions
- [`pages/conversations/widgets/merge_confirmation_dialog.dart`](api/app-dart/pages_conversations_widgets_merge_confirmation_dialog_dart.md) — 0 classes/types, 3 functions
- [`pages/conversations/widgets/move_to_folder_sheet.dart`](api/app-dart/pages_conversations_widgets_move_to_folder_sheet_dart.md) — 2 classes/types, 0 functions
- [`pages/conversations/widgets/offline_sync_storage_sheet.dart`](api/app-dart/pages_conversations_widgets_offline_sync_storage_sheet_dart.md) — 2 classes/types, 0 functions
- [`pages/conversations/widgets/processing_capture.dart`](api/app-dart/pages_conversations_widgets_processing_capture_dart.md) — 7 classes/types, 0 functions
- [`pages/conversations/widgets/processing_conversation_row.dart`](api/app-dart/pages_conversations_widgets_processing_conversation_row_dart.md) — 1 classes/types, 0 functions
- [`pages/conversations/widgets/recording_list_item.dart`](api/app-dart/pages_conversations_widgets_recording_list_item_dart.md) — 2 classes/types, 0 functions
- [`pages/conversations/widgets/status_action_pill.dart`](api/app-dart/pages_conversations_widgets_status_action_pill_dart.md) — 0 classes/types, 1 functions
- [`pages/conversations/widgets/sync_details_sheet.dart`](api/app-dart/pages_conversations_widgets_sync_details_sheet_dart.md) — 1 classes/types, 0 functions
- [`pages/conversations/widgets/sync_error_card.dart`](api/app-dart/pages_conversations_widgets_sync_error_card_dart.md) — 1 classes/types, 0 functions
- [`pages/conversations/widgets/sync_step_bar.dart`](api/app-dart/pages_conversations_widgets_sync_step_bar_dart.md) — 1 classes/types, 0 functions
- [`pages/conversations/widgets/synced_conversation_list_item.dart`](api/app-dart/pages_conversations_widgets_synced_conversation_list_item_dart.md) — 2 classes/types, 0 functions
- [`pages/conversations/widgets/too_old_recording_help.dart`](api/app-dart/pages_conversations_widgets_too_old_recording_help_dart.md) — 1 classes/types, 0 functions
- [`pages/conversations/widgets/v3_live_placeholder_row.dart`](api/app-dart/pages_conversations_widgets_v3_live_placeholder_row_dart.md) — 1 classes/types, 0 functions

### `pages/entities/`

- [`pages/entities/entity_page.dart`](api/app-dart/pages_entities_entity_page_dart.md) — 9 classes/types, 0 functions

### `pages/episodes/`

- [`pages/episodes/episode_content.dart`](api/app-dart/pages_episodes_episode_content_dart.md) — 5 classes/types, 0 functions
- [`pages/episodes/episode_moments_section.dart`](api/app-dart/pages_episodes_episode_moments_section_dart.md) — 3 classes/types, 0 functions
- [`pages/episodes/episode_page.dart`](api/app-dart/pages_episodes_episode_page_dart.md) — 6 classes/types, 0 functions
- [`pages/episodes/episode_presentation.dart`](api/app-dart/pages_episodes_episode_presentation_dart.md) — 0 classes/types, 6 functions
- [`pages/episodes/episode_sections.dart`](api/app-dart/pages_episodes_episode_sections_dart.md) — 4 classes/types, 0 functions
- [`pages/episodes/finish_capture.dart`](api/app-dart/pages_episodes_finish_capture_dart.md) — 1 classes/types, 3 functions
- [`pages/episodes/finished_capture_page.dart`](api/app-dart/pages_episodes_finished_capture_page_dart.md) — 2 classes/types, 0 functions
- [`pages/episodes/live_episode_clock.dart`](api/app-dart/pages_episodes_live_episode_clock_dart.md) — 2 classes/types, 0 functions
- [`pages/episodes/live_episode_page.dart`](api/app-dart/pages_episodes_live_episode_page_dart.md) — 6 classes/types, 1 functions
- [`pages/episodes/live_episode_row.dart`](api/app-dart/pages_episodes_live_episode_row_dart.md) — 3 classes/types, 0 functions
- [`pages/episodes/live_preview_transcript.dart`](api/app-dart/pages_episodes_live_preview_transcript_dart.md) — 5 classes/types, 0 functions
- [`pages/episodes/live_transcript_view.dart`](api/app-dart/pages_episodes_live_transcript_view_dart.md) — 9 classes/types, 0 functions
- [`pages/episodes/previous_episode_link.dart`](api/app-dart/pages_episodes_previous_episode_link_dart.md) — 4 classes/types, 0 functions
- [`pages/episodes/start_trimmed_text.dart`](api/app-dart/pages_episodes_start_trimmed_text_dart.md) — 1 classes/types, 0 functions

### `pages/goals/`

- [`pages/goals/goals_page.dart`](api/app-dart/pages_goals_goals_page_dart.md) — 2 classes/types, 0 functions

### `pages/held_audio/`

- [`pages/held_audio/held_audio_views.dart`](api/app-dart/pages_held_audio_held_audio_views_dart.md) — 2 classes/types, 4 functions
- [`pages/held_audio/processing_backlog_view.dart`](api/app-dart/pages_held_audio_processing_backlog_view_dart.md) — 1 classes/types, 0 functions

### `pages/home/`

- [`pages/home/device.dart`](api/app-dart/pages_home_device_dart.md) — 1 classes/types, 0 functions
- [`pages/home/firmware_mixin.dart`](api/app-dart/pages_home_firmware_mixin_dart.md) — 2 classes/types, 1 functions
- [`pages/home/firmware_update.dart`](api/app-dart/pages_home_firmware_update_dart.md) — 2 classes/types, 0 functions
- [`pages/home/firmware_update_dialog.dart`](api/app-dart/pages_home_firmware_update_dialog_dart.md) — 3 classes/types, 0 functions
- [`pages/home/home_content.dart`](api/app-dart/pages_home_home_content_dart.md) — 2 classes/types, 0 functions
- [`pages/home/home_deep_links.dart`](api/app-dart/pages_home_home_deep_links_dart.md) — 1 classes/types, 2 functions
- [`pages/home/home_navigation.dart`](api/app-dart/pages_home_home_navigation_dart.md) — 0 classes/types, 3 functions
- [`pages/home/home_prompt_gate.dart`](api/app-dart/pages_home_home_prompt_gate_dart.md) — 1 classes/types, 0 functions
- [`pages/home/home_widgets_publisher.dart`](api/app-dart/pages_home_home_widgets_publisher_dart.md) — 1 classes/types, 0 functions
- [`pages/home/item_list_sheet.dart`](api/app-dart/pages_home_item_list_sheet_dart.md) — 5 classes/types, 1 functions
- [`pages/home/omiglass_ota_update.dart`](api/app-dart/pages_home_omiglass_ota_update_dart.md) — 3 classes/types, 0 functions
- [`pages/home/page.dart`](api/app-dart/pages_home_page_dart.md) — 7 classes/types, 0 functions
- [`pages/home/widgets/battery_info_widget.dart`](api/app-dart/pages_home_widgets_battery_info_widget_dart.md) — 12 classes/types, 0 functions
- [`pages/home/widgets/daily_summary_card.dart`](api/app-dart/pages_home_widgets_daily_summary_card_dart.md) — 1 classes/types, 0 functions
- [`pages/home/widgets/home_daily_recaps.dart`](api/app-dart/pages_home_widgets_home_daily_recaps_dart.md) — 3 classes/types, 0 functions
- [`pages/home/widgets/home_daily_recaps_setting.dart`](api/app-dart/pages_home_widgets_home_daily_recaps_setting_dart.md) — 0 classes/types, 1 functions
- [`pages/home/widgets/home_recording_bar.dart`](api/app-dart/pages_home_widgets_home_recording_bar_dart.md) — 2 classes/types, 0 functions
- [`pages/home/widgets/home_tab_switcher.dart`](api/app-dart/pages_home_widgets_home_tab_switcher_dart.md) — 1 classes/types, 0 functions
- [`pages/home/widgets/monthly_switch_sheet.dart`](api/app-dart/pages_home_widgets_monthly_switch_sheet_dart.md) — 2 classes/types, 0 functions
- [`pages/home/widgets/payment_issue_row.dart`](api/app-dart/pages_home_widgets_payment_issue_row_dart.md) — 2 classes/types, 0 functions
- [`pages/home/widgets/quiet_payer_row.dart`](api/app-dart/pages_home_widgets_quiet_payer_row_dart.md) — 5 classes/types, 0 functions

### `pages/memories/`

- [`pages/memories/page.dart`](api/app-dart/pages_memories_page_dart.md) — 3 classes/types, 0 functions
- [`pages/memories/widgets/memories_load_error.dart`](api/app-dart/pages_memories_widgets_memories_load_error_dart.md) — 3 classes/types, 0 functions
- [`pages/memories/widgets/memory_delete_undo.dart`](api/app-dart/pages_memories_widgets_memory_delete_undo_dart.md) — 0 classes/types, 2 functions
- [`pages/memories/widgets/memory_dialog.dart`](api/app-dart/pages_memories_widgets_memory_dialog_dart.md) — 2 classes/types, 0 functions
- [`pages/memories/widgets/memory_edit_sheet.dart`](api/app-dart/pages_memories_widgets_memory_edit_sheet_dart.md) — 3 classes/types, 1 functions
- [`pages/memories/widgets/memory_graph_catalog.dart`](api/app-dart/pages_memories_widgets_memory_graph_catalog_dart.md) — 1 classes/types, 0 functions
- [`pages/memories/widgets/memory_graph_page.dart`](api/app-dart/pages_memories_widgets_memory_graph_page_dart.md) — 10 classes/types, 1 functions
- [`pages/memories/widgets/memory_history_status_banner.dart`](api/app-dart/pages_memories_widgets_memory_history_status_banner_dart.md) — 1 classes/types, 0 functions
- [`pages/memories/widgets/memory_item.dart`](api/app-dart/pages_memories_widgets_memory_item_dart.md) — 1 classes/types, 0 functions
- [`pages/memories/widgets/memory_management_sheet.dart`](api/app-dart/pages_memories_widgets_memory_management_sheet_dart.md) — 1 classes/types, 0 functions

### `pages/on_device/`

- [`pages/on_device/free_cap_sheet.dart`](api/app-dart/pages_on_device_free_cap_sheet_dart.md) — 2 classes/types, 0 functions
- [`pages/on_device/on_device_at_cap_sheet.dart`](api/app-dart/pages_on_device_on_device_at_cap_sheet_dart.md) — 3 classes/types, 0 functions
- [`pages/on_device/on_device_components.dart`](api/app-dart/pages_on_device_on_device_components_dart.md) — 6 classes/types, 1 functions
- [`pages/on_device/on_device_provenance_section.dart`](api/app-dart/pages_on_device_on_device_provenance_section_dart.md) — 4 classes/types, 1 functions
- [`pages/on_device/on_device_queue_banner.dart`](api/app-dart/pages_on_device_on_device_queue_banner_dart.md) — 6 classes/types, 3 functions
- [`pages/on_device/on_device_schedule_page.dart`](api/app-dart/pages_on_device_on_device_schedule_page_dart.md) — 1 classes/types, 1 functions
- [`pages/on_device/on_device_settings_page.dart`](api/app-dart/pages_on_device_on_device_settings_page_dart.md) — 5 classes/types, 1 functions
- [`pages/on_device/on_device_setup_page.dart`](api/app-dart/pages_on_device_on_device_setup_page_dart.md) — 3 classes/types, 1 functions
- [`pages/on_device/on_phone_banner.dart`](api/app-dart/pages_on_device_on_phone_banner_dart.md) — 1 classes/types, 0 functions

### `pages/onboarding/`

- [`pages/onboarding/ai_consent_widget.dart`](api/app-dart/pages_onboarding_ai_consent_widget_dart.md) — 2 classes/types, 0 functions
- [`pages/onboarding/apple_watch_permission_page.dart`](api/app-dart/pages_onboarding_apple_watch_permission_page_dart.md) — 2 classes/types, 0 functions
- [`pages/onboarding/auth.dart`](api/app-dart/pages_onboarding_auth_dart.md) — 2 classes/types, 0 functions
- [`pages/onboarding/complete_screen.dart`](api/app-dart/pages_onboarding_complete_screen_dart.md) — 2 classes/types, 0 functions
- [`pages/onboarding/find_device/found_devices.dart`](api/app-dart/pages_onboarding_find_device_found_devices_dart.md) — 2 classes/types, 0 functions
- [`pages/onboarding/find_device/page.dart`](api/app-dart/pages_onboarding_find_device_page_dart.md) — 2 classes/types, 0 functions
- [`pages/onboarding/find_device/pairing_failure_card.dart`](api/app-dart/pages_onboarding_find_device_pairing_failure_card_dart.md) — 2 classes/types, 1 functions
- [`pages/onboarding/first_capture_layout.dart`](api/app-dart/pages_onboarding_first_capture_layout_dart.md) — 1 classes/types, 0 functions
- [`pages/onboarding/found_omi/found_omi_widget.dart`](api/app-dart/pages_onboarding_found_omi_found_omi_widget_dart.md) — 4 classes/types, 0 functions
- [`pages/onboarding/goal_text_cleanup.dart`](api/app-dart/pages_onboarding_goal_text_cleanup_dart.md) — 0 classes/types, 1 functions
- [`pages/onboarding/guided_voice_controller.dart`](api/app-dart/pages_onboarding_guided_voice_controller_dart.md) — 7 classes/types, 0 functions
- [`pages/onboarding/guided_voice_io.dart`](api/app-dart/pages_onboarding_guided_voice_io_dart.md) — 1 classes/types, 0 functions
- [`pages/onboarding/guided_voice_payoff.dart`](api/app-dart/pages_onboarding_guided_voice_payoff_dart.md) — 1 classes/types, 0 functions
- [`pages/onboarding/interactive_device_onboarding/interactive_device_onboarding_wrapper.dart`](api/app-dart/pages_onboarding_interactive_device_onboarding_interactive_device_onboarding_wrapper_dart.md) — 2 classes/types, 0 functions
- [`pages/onboarding/interactive_device_onboarding/steps/all_set_step.dart`](api/app-dart/pages_onboarding_interactive_device_onboarding_steps_all_set_step_dart.md) — 2 classes/types, 0 functions
- [`pages/onboarding/interactive_device_onboarding/steps/double_press_config_step.dart`](api/app-dart/pages_onboarding_interactive_device_onboarding_steps_double_press_config_step_dart.md) — 2 classes/types, 0 functions
- [`pages/onboarding/interactive_device_onboarding/steps/power_cycle_step.dart`](api/app-dart/pages_onboarding_interactive_device_onboarding_steps_power_cycle_step_dart.md) — 2 classes/types, 0 functions
- [`pages/onboarding/interactive_device_onboarding/steps/single_press_step.dart`](api/app-dart/pages_onboarding_interactive_device_onboarding_steps_single_press_step_dart.md) — 3 classes/types, 1 functions
- [`pages/onboarding/interactive_device_onboarding/steps/transcription_demo_step.dart`](api/app-dart/pages_onboarding_interactive_device_onboarding_steps_transcription_demo_step_dart.md) — 2 classes/types, 0 functions
- [`pages/onboarding/interactive_device_onboarding/steps/voice_reply_step.dart`](api/app-dart/pages_onboarding_interactive_device_onboarding_steps_voice_reply_step_dart.md) — 6 classes/types, 0 functions
- [`pages/onboarding/interactive_device_onboarding/widgets/double_tap_demo_animation.dart`](api/app-dart/pages_onboarding_interactive_device_onboarding_widgets_double_tap_demo_animation_dart.md) — 8 classes/types, 0 functions
- [`pages/onboarding/interactive_device_onboarding/widgets/onboarding_intro_screen.dart`](api/app-dart/pages_onboarding_interactive_device_onboarding_widgets_onboarding_intro_screen_dart.md) — 2 classes/types, 0 functions
- [`pages/onboarding/interactive_device_onboarding/widgets/onboarding_step_scaffold.dart`](api/app-dart/pages_onboarding_interactive_device_onboarding_widgets_onboarding_step_scaffold_dart.md) — 3 classes/types, 0 functions
- [`pages/onboarding/knowledge_graph_step.dart`](api/app-dart/pages_onboarding_knowledge_graph_step_dart.md) — 1 classes/types, 0 functions
- [`pages/onboarding/name/name_widget.dart`](api/app-dart/pages_onboarding_name_name_widget_dart.md) — 2 classes/types, 0 functions
- [`pages/onboarding/onboarding_step_telemetry.dart`](api/app-dart/pages_onboarding_onboarding_step_telemetry_dart.md) — 2 classes/types, 0 functions
- [`pages/onboarding/permissions/onboarding_permission_decision.dart`](api/app-dart/pages_onboarding_permissions_onboarding_permission_decision_dart.md) — 1 classes/types, 1 functions
- [`pages/onboarding/permissions/onboarding_permissions_panel.dart`](api/app-dart/pages_onboarding_permissions_onboarding_permissions_panel_dart.md) — 5 classes/types, 4 functions
- [`pages/onboarding/permissions/permissions_checker.dart`](api/app-dart/pages_onboarding_permissions_permissions_checker_dart.md) — 2 classes/types, 1 functions
- [`pages/onboarding/permissions/permissions_widget.dart`](api/app-dart/pages_onboarding_permissions_permissions_widget_dart.md) — 1 classes/types, 0 functions
- [`pages/onboarding/primary_language/primary_language_widget.dart`](api/app-dart/pages_onboarding_primary_language_primary_language_widget_dart.md) — 4 classes/types, 0 functions
- [`pages/onboarding/setup_page.dart`](api/app-dart/pages_onboarding_setup_page_dart.md) — 4 classes/types, 0 functions
- [`pages/onboarding/signup_offers.dart`](api/app-dart/pages_onboarding_signup_offers_dart.md) — 0 classes/types, 3 functions
- [`pages/onboarding/speech_profile_widget.dart`](api/app-dart/pages_onboarding_speech_profile_widget_dart.md) — 2 classes/types, 0 functions
- [`pages/onboarding/variants/pocket/pocket_onboarding_flow.dart`](api/app-dart/pages_onboarding_variants_pocket_pocket_onboarding_flow_dart.md) — 2 classes/types, 0 functions
- [`pages/onboarding/variants/pocket/pocket_pairing_step.dart`](api/app-dart/pages_onboarding_variants_pocket_pocket_pairing_step_dart.md) — 2 classes/types, 0 functions
- [`pages/onboarding/variants/yinka/activation/activation_capture.dart`](api/app-dart/pages_onboarding_variants_yinka_activation_activation_capture_dart.md) — 5 classes/types, 0 functions
- [`pages/onboarding/variants/yinka/activation/activation_flow.dart`](api/app-dart/pages_onboarding_variants_yinka_activation_activation_flow_dart.md) — 23 classes/types, 0 functions
- [`pages/onboarding/variants/yinka/activation/activation_motion.dart`](api/app-dart/pages_onboarding_variants_yinka_activation_activation_motion_dart.md) — 11 classes/types, 1 functions
- [`pages/onboarding/variants/yinka/activation/activation_visuals.dart`](api/app-dart/pages_onboarding_variants_yinka_activation_activation_visuals_dart.md) — 6 classes/types, 0 functions
- [`pages/onboarding/variants/yinka/activation/onboarding_plans_sheet.dart`](api/app-dart/pages_onboarding_variants_yinka_activation_onboarding_plans_sheet_dart.md) — 2 classes/types, 0 functions
- [`pages/onboarding/variants/yinka/connect_omi_step.dart`](api/app-dart/pages_onboarding_variants_yinka_connect_omi_step_dart.md) — 5 classes/types, 0 functions
- [`pages/onboarding/variants/yinka/name_widget.dart`](api/app-dart/pages_onboarding_variants_yinka_name_widget_dart.md) — 2 classes/types, 0 functions
- [`pages/onboarding/variants/yinka/permissions_widget.dart`](api/app-dart/pages_onboarding_variants_yinka_permissions_widget_dart.md) — 4 classes/types, 0 functions
- [`pages/onboarding/variants/yinka/primary_language_widget.dart`](api/app-dart/pages_onboarding_variants_yinka_primary_language_widget_dart.md) — 4 classes/types, 0 functions
- [`pages/onboarding/variants/yinka/widgets/onboarding_card.dart`](api/app-dart/pages_onboarding_variants_yinka_widgets_onboarding_card_dart.md) — 4 classes/types, 0 functions
- [`pages/onboarding/variants/yinka/widgets/onboarding_plain_step.dart`](api/app-dart/pages_onboarding_variants_yinka_widgets_onboarding_plain_step_dart.md) — 2 classes/types, 0 functions
- [`pages/onboarding/variants/yinka/widgets/onboarding_step_layout.dart`](api/app-dart/pages_onboarding_variants_yinka_widgets_onboarding_step_layout_dart.md) — 1 classes/types, 0 functions
- [`pages/onboarding/variants/yinka/yinka_onboarding_flow.dart`](api/app-dart/pages_onboarding_variants_yinka_yinka_onboarding_flow_dart.md) — 4 classes/types, 0 functions
- [`pages/onboarding/web_onboarding_page.dart`](api/app-dart/pages_onboarding_web_onboarding_page_dart.md) — 3 classes/types, 0 functions
- [`pages/onboarding/widgets/onboarding_card.dart`](api/app-dart/pages_onboarding_widgets_onboarding_card_dart.md) — 2 classes/types, 0 functions
- [`pages/onboarding/widgets/onboarding_step_layout.dart`](api/app-dart/pages_onboarding_widgets_onboarding_step_layout_dart.md) — 1 classes/types, 0 functions
- [`pages/onboarding/wrapper.dart`](api/app-dart/pages_onboarding_wrapper_dart.md) — 3 classes/types, 0 functions

### `pages/payments/`

- [`pages/payments/models/payment_method_config.dart`](api/app-dart/pages_payments_models_payment_method_config_dart.md) — 2 classes/types, 0 functions
- [`pages/payments/payment_method_provider.dart`](api/app-dart/pages_payments_payment_method_provider_dart.md) — 3 classes/types, 1 functions
- [`pages/payments/payments_page.dart`](api/app-dart/pages_payments_payments_page_dart.md) — 2 classes/types, 0 functions
- [`pages/payments/stripe_connect_setup.dart`](api/app-dart/pages_payments_stripe_connect_setup_dart.md) — 2 classes/types, 0 functions
- [`pages/payments/widgets/country_bottom_sheet.dart`](api/app-dart/pages_payments_widgets_country_bottom_sheet_dart.md) — 2 classes/types, 0 functions
- [`pages/payments/widgets/payment_method_card.dart`](api/app-dart/pages_payments_widgets_payment_method_card_dart.md) — 1 classes/types, 0 functions

### `pages/paywall/`

- [`pages/paywall/outline_paywall_page.dart`](api/app-dart/pages_paywall_outline_paywall_page_dart.md) — 6 classes/types, 0 functions
- [`pages/paywall/paywall_checkout.dart`](api/app-dart/pages_paywall_paywall_checkout_dart.md) — 3 classes/types, 0 functions
- [`pages/paywall/paywall_router.dart`](api/app-dart/pages_paywall_paywall_router_dart.md) — 0 classes/types, 2 functions
- [`pages/paywall/trial_paywall_page.dart`](api/app-dart/pages_paywall_trial_paywall_page_dart.md) — 20 classes/types, 0 functions
- [`pages/paywall/trial_upsell_sheet.dart`](api/app-dart/pages_paywall_trial_upsell_sheet_dart.md) — 2 classes/types, 0 functions
- [`pages/paywall/value_moment_paywall.dart`](api/app-dart/pages_paywall_value_moment_paywall_dart.md) — 1 classes/types, 3 functions
- [`pages/paywall/web_paywall_page.dart`](api/app-dart/pages_paywall_web_paywall_page_dart.md) — 2 classes/types, 0 functions

### `pages/phone_calls/`

- [`pages/phone_calls/active_call_banner.dart`](api/app-dart/pages_phone_calls_active_call_banner_dart.md) — 6 classes/types, 0 functions
- [`pages/phone_calls/active_call_page.dart`](api/app-dart/pages_phone_calls_active_call_page_dart.md) — 13 classes/types, 0 functions
- [`pages/phone_calls/phone_calls_page.dart`](api/app-dart/pages_phone_calls_phone_calls_page_dart.md) — 5 classes/types, 0 functions
- [`pages/phone_calls/phone_setup_intro_page.dart`](api/app-dart/pages_phone_calls_phone_setup_intro_page_dart.md) — 2 classes/types, 0 functions
- [`pages/phone_calls/phone_setup_number_page.dart`](api/app-dart/pages_phone_calls_phone_setup_number_page_dart.md) — 5 classes/types, 0 functions
- [`pages/phone_calls/phone_setup_verify_page.dart`](api/app-dart/pages_phone_calls_phone_setup_verify_page_dart.md) — 3 classes/types, 0 functions

### `pages/referral/`

- [`pages/referral/referral_page.dart`](api/app-dart/pages_referral_referral_page_dart.md) — 4 classes/types, 2 functions

### `pages/review/`

- [`pages/review/dream_report_page.dart`](api/app-dart/pages_review_dream_report_page_dart.md) — 7 classes/types, 1 functions
- [`pages/review/recent_changes_page.dart`](api/app-dart/pages_review_recent_changes_page_dart.md) — 2 classes/types, 2 functions
- [`pages/review/review_item_sheet.dart`](api/app-dart/pages_review_review_item_sheet_dart.md) — 17 classes/types, 2 functions
- [`pages/review/review_page.dart`](api/app-dart/pages_review_review_page_dart.md) — 5 classes/types, 0 functions
- [`pages/review/widgets/open_loop_card.dart`](api/app-dart/pages_review_widgets_open_loop_card_dart.md) — 1 classes/types, 1 functions
- [`pages/review/widgets/recent_change_groups.dart`](api/app-dart/pages_review_widgets_recent_change_groups_dart.md) — 2 classes/types, 7 functions
- [`pages/review/widgets/recent_change_row.dart`](api/app-dart/pages_review_widgets_recent_change_row_dart.md) — 4 classes/types, 0 functions
- [`pages/review/widgets/recent_change_sheet.dart`](api/app-dart/pages_review_widgets_recent_change_sheet_dart.md) — 3 classes/types, 0 functions
- [`pages/review/widgets/review_entry_card.dart`](api/app-dart/pages_review_widgets_review_entry_card_dart.md) — 2 classes/types, 0 functions
- [`pages/review/widgets/review_parts.dart`](api/app-dart/pages_review_widgets_review_parts_dart.md) — 7 classes/types, 4 functions
- [`pages/review/widgets/review_question_card.dart`](api/app-dart/pages_review_widgets_review_question_card_dart.md) — 1 classes/types, 1 functions

### `pages/search/`

- [`pages/search/global_search.dart`](api/app-dart/pages_search_global_search_dart.md) — 12 classes/types, 2 functions

### `pages/settings/`

- [`pages/settings/ai_app_generator_page.dart`](api/app-dart/pages_settings_ai_app_generator_page_dart.md) — 8 classes/types, 0 functions
- [`pages/settings/ai_app_generator_provider.dart`](api/app-dart/pages_settings_ai_app_generator_provider_dart.md) — 3 classes/types, 0 functions
- [`pages/settings/apple_health_detail_page.dart`](api/app-dart/pages_settings_apple_health_detail_page_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/asana_settings_page.dart`](api/app-dart/pages_settings_asana_settings_page_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/change_name_widget.dart`](api/app-dart/pages_settings_change_name_widget_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/chat_apps/channel_chats_page.dart`](api/app-dart/pages_settings_chat_apps_channel_chats_page_dart.md) — 4 classes/types, 0 functions
- [`pages/settings/chat_apps/channel_link_waiter.dart`](api/app-dart/pages_settings_chat_apps_channel_link_waiter_dart.md) — 1 classes/types, 0 functions
- [`pages/settings/chat_apps/channel_settings_page.dart`](api/app-dart/pages_settings_chat_apps_channel_settings_page_dart.md) — 3 classes/types, 0 functions
- [`pages/settings/chat_apps/chat_app_widgets.dart`](api/app-dart/pages_settings_chat_apps_chat_app_widgets_dart.md) — 9 classes/types, 2 functions
- [`pages/settings/chat_apps/chat_apps_page.dart`](api/app-dart/pages_settings_chat_apps_chat_apps_page_dart.md) — 10 classes/types, 0 functions
- [`pages/settings/chat_apps/chat_apps_problem.dart`](api/app-dart/pages_settings_chat_apps_chat_apps_problem_dart.md) — 2 classes/types, 1 functions
- [`pages/settings/chat_apps/imessage_connect_sheet.dart`](api/app-dart/pages_settings_chat_apps_imessage_connect_sheet_dart.md) — 1 classes/types, 13 functions
- [`pages/settings/chat_apps/telegram_connect_sheet.dart`](api/app-dart/pages_settings_chat_apps_telegram_connect_sheet_dart.md) — 3 classes/types, 6 functions
- [`pages/settings/chat_apps/whatsapp_waitlist_sheet.dart`](api/app-dart/pages_settings_chat_apps_whatsapp_waitlist_sheet_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/clickup_settings_page.dart`](api/app-dart/pages_settings_clickup_settings_page_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/connect_agent/agent_key_sheet.dart`](api/app-dart/pages_settings_connect_agent_agent_key_sheet_dart.md) — 4 classes/types, 0 functions
- [`pages/settings/connect_agent/chatgpt_connect_sheet.dart`](api/app-dart/pages_settings_connect_agent_chatgpt_connect_sheet_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/connect_agent/chatgpt_page.dart`](api/app-dart/pages_settings_connect_agent_chatgpt_page_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/connect_agent/connect_agent_page.dart`](api/app-dart/pages_settings_connect_agent_connect_agent_page_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/connect_agent/connect_agent_widgets.dart`](api/app-dart/pages_settings_connect_agent_connect_agent_widgets_dart.md) — 3 classes/types, 0 functions
- [`pages/settings/conversation_display_settings.dart`](api/app-dart/pages_settings_conversation_display_settings_dart.md) — 3 classes/types, 0 functions
- [`pages/settings/conversation_timeout_dialog.dart`](api/app-dart/pages_settings_conversation_timeout_dialog_dart.md) — 1 classes/types, 0 functions
- [`pages/settings/custom_vocabulary_page.dart`](api/app-dart/pages_settings_custom_vocabulary_page_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/daily_summary_detail_page.dart`](api/app-dart/pages_settings_daily_summary_detail_page_dart.md) — 2 classes/types, 1 functions
- [`pages/settings/data_export.dart`](api/app-dart/pages_settings_data_export_dart.md) — 3 classes/types, 0 functions
- [`pages/settings/data_export_files.dart`](api/app-dart/pages_settings_data_export_files_dart.md) — 0 classes/types, 1 functions
- [`pages/settings/data_privacy_page.dart`](api/app-dart/pages_settings_data_privacy_page_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/delete_account.dart`](api/app-dart/pages_settings_delete_account_dart.md) — 10 classes/types, 0 functions
- [`pages/settings/developer.dart`](api/app-dart/pages_settings_developer_dart.md) — 4 classes/types, 0 functions
- [`pages/settings/developer_firmware_flash_page.dart`](api/app-dart/pages_settings_developer_firmware_flash_page_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/developer_mcp_section.dart`](api/app-dart/pages_settings_developer_mcp_section_dart.md) — 7 classes/types, 0 functions
- [`pages/settings/device/device_catching_up_card.dart`](api/app-dart/pages_settings_device_device_catching_up_card_dart.md) — 1 classes/types, 0 functions
- [`pages/settings/device/device_control_sheets.dart`](api/app-dart/pages_settings_device_device_control_sheets_dart.md) — 2 classes/types, 2 functions
- [`pages/settings/device/device_info_groups.dart`](api/app-dart/pages_settings_device_device_info_groups_dart.md) — 1 classes/types, 0 functions
- [`pages/settings/device/device_live_sections.dart`](api/app-dart/pages_settings_device_device_live_sections_dart.md) — 4 classes/types, 0 functions
- [`pages/settings/device/device_page_header.dart`](api/app-dart/pages_settings_device_device_page_header_dart.md) — 4 classes/types, 0 functions
- [`pages/settings/device/heard_today.dart`](api/app-dart/pages_settings_device_heard_today_dart.md) — 0 classes/types, 1 functions
- [`pages/settings/device_diagnostics.dart`](api/app-dart/pages_settings_device_diagnostics_dart.md) — 6 classes/types, 3 functions
- [`pages/settings/device_settings.dart`](api/app-dart/pages_settings_device_settings_dart.md) — 4 classes/types, 0 functions
- [`pages/settings/fair_use_page.dart`](api/app-dart/pages_settings_fair_use_page_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/google_calendar_selection_page.dart`](api/app-dart/pages_settings_google_calendar_selection_page_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/google_tasks_settings_page.dart`](api/app-dart/pages_settings_google_tasks_settings_page_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/import_history_page.dart`](api/app-dart/pages_settings_import_history_page_dart.md) — 5 classes/types, 3 functions
- [`pages/settings/integration_selection_card.dart`](api/app-dart/pages_settings_integration_selection_card_dart.md) — 5 classes/types, 0 functions
- [`pages/settings/integration_settings_page.dart`](api/app-dart/pages_settings_integration_settings_page_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/integrations_page.dart`](api/app-dart/pages_settings_integrations_page_dart.md) — 4 classes/types, 0 functions
- [`pages/settings/language_selection_dialog.dart`](api/app-dart/pages_settings_language_selection_dialog_dart.md) — 3 classes/types, 0 functions
- [`pages/settings/language_settings_page.dart`](api/app-dart/pages_settings_language_settings_page_dart.md) — 3 classes/types, 0 functions
- [`pages/settings/notifications_settings_page.dart`](api/app-dart/pages_settings_notifications_settings_page_dart.md) — 4 classes/types, 0 functions
- [`pages/settings/payment_webview_page.dart`](api/app-dart/pages_settings_payment_webview_page_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/people.dart`](api/app-dart/pages_settings_people_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/people_clean_up_page.dart`](api/app-dart/pages_settings_people_clean_up_page_dart.md) — 3 classes/types, 0 functions
- [`pages/settings/permissions_page.dart`](api/app-dart/pages_settings_permissions_page_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/person_detail_page.dart`](api/app-dart/pages_settings_person_detail_page_dart.md) — 8 classes/types, 0 functions
- [`pages/settings/person_name_dialog.dart`](api/app-dart/pages_settings_person_name_dialog_dart.md) — 0 classes/types, 2 functions
- [`pages/settings/phone_call_settings_page.dart`](api/app-dart/pages_settings_phone_call_settings_page_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/profile.dart`](api/app-dart/pages_settings_profile_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/restore_account.dart`](api/app-dart/pages_settings_restore_account_dart.md) — 4 classes/types, 0 functions
- [`pages/settings/settings_destinations.dart`](api/app-dart/pages_settings_settings_destinations_dart.md) — 0 classes/types, 5 functions
- [`pages/settings/settings_drawer.dart`](api/app-dart/pages_settings_settings_drawer_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/settings_groups.dart`](api/app-dart/pages_settings_settings_groups_dart.md) — 13 classes/types, 0 functions
- [`pages/settings/settings_search_index.dart`](api/app-dart/pages_settings_settings_search_index_dart.md) — 3 classes/types, 1 functions
- [`pages/settings/sign_out.dart`](api/app-dart/pages_settings_sign_out_dart.md) — 0 classes/types, 2 functions
- [`pages/settings/task_integrations_page.dart`](api/app-dart/pages_settings_task_integrations_page_dart.md) — 4 classes/types, 0 functions
- [`pages/settings/todoist_settings_page.dart`](api/app-dart/pages_settings_todoist_settings_page_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/transcription/json_editor_page.dart`](api/app-dart/pages_settings_transcription_json_editor_page_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/transcription/stt_language.dart`](api/app-dart/pages_settings_transcription_stt_language_dart.md) — 0 classes/types, 1 functions
- [`pages/settings/transcription/transcription_dialogs.dart`](api/app-dart/pages_settings_transcription_transcription_dialogs_dart.md) — 0 classes/types, 1 functions
- [`pages/settings/transcription/transcription_fields.dart`](api/app-dart/pages_settings_transcription_transcription_fields_dart.md) — 9 classes/types, 0 functions
- [`pages/settings/transcription/transcription_phone_setup.dart`](api/app-dart/pages_settings_transcription_transcription_phone_setup_dart.md) — 3 classes/types, 0 functions
- [`pages/settings/transcription/transcription_sections.dart`](api/app-dart/pages_settings_transcription_transcription_sections_dart.md) — 5 classes/types, 1 functions
- [`pages/settings/transcription_settings_page.dart`](api/app-dart/pages_settings_transcription_settings_page_dart.md) — 3 classes/types, 0 functions
- [`pages/settings/usage_page.dart`](api/app-dart/pages_settings_usage_page_dart.md) — 4 classes/types, 0 functions
- [`pages/settings/voice_settings_page.dart`](api/app-dart/pages_settings_voice_settings_page_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/widgets/cancel_subscription_sheet.dart`](api/app-dart/pages_settings_widgets_cancel_subscription_sheet_dart.md) — 7 classes/types, 0 functions
- [`pages/settings/widgets/create_dev_api_key_sheet.dart`](api/app-dart/pages_settings_widgets_create_dev_api_key_sheet_dart.md) — 3 classes/types, 0 functions
- [`pages/settings/widgets/create_mcp_api_key_dialog.dart`](api/app-dart/pages_settings_widgets_create_mcp_api_key_dialog_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/widgets/dev_api_key_created_dialog.dart`](api/app-dart/pages_settings_widgets_dev_api_key_created_dialog_dart.md) — 1 classes/types, 0 functions
- [`pages/settings/widgets/dev_api_key_list_item.dart`](api/app-dart/pages_settings_widgets_dev_api_key_list_item_dart.md) — 1 classes/types, 0 functions
- [`pages/settings/widgets/developer_api_keys_section.dart`](api/app-dart/pages_settings_widgets_developer_api_keys_section_dart.md) — 1 classes/types, 0 functions
- [`pages/settings/widgets/ignored_voices_sheet.dart`](api/app-dart/pages_settings_widgets_ignored_voices_sheet_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/widgets/leave_flow_widgets.dart`](api/app-dart/pages_settings_widgets_leave_flow_widgets_dart.md) — 8 classes/types, 0 functions
- [`pages/settings/widgets/live_activity_settings.dart`](api/app-dart/pages_settings_widgets_live_activity_settings_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/widgets/mcp_api_key_created_dialog.dart`](api/app-dart/pages_settings_widgets_mcp_api_key_created_dialog_dart.md) — 1 classes/types, 0 functions
- [`pages/settings/widgets/mcp_api_key_list_item.dart`](api/app-dart/pages_settings_widgets_mcp_api_key_list_item_dart.md) — 1 classes/types, 0 functions
- [`pages/settings/widgets/people_list.dart`](api/app-dart/pages_settings_widgets_people_list_dart.md) — 5 classes/types, 4 functions
- [`pages/settings/widgets/person_avatar.dart`](api/app-dart/pages_settings_widgets_person_avatar_dart.md) — 1 classes/types, 0 functions
- [`pages/settings/widgets/person_confidence.dart`](api/app-dart/pages_settings_widgets_person_confidence_dart.md) — 5 classes/types, 5 functions
- [`pages/settings/widgets/plans/contextual_plans.dart`](api/app-dart/pages_settings_widgets_plans_contextual_plans_dart.md) — 9 classes/types, 2 functions
- [`pages/settings/widgets/plans/plan_cards.dart`](api/app-dart/pages_settings_widgets_plans_plan_cards_dart.md) — 8 classes/types, 0 functions
- [`pages/settings/widgets/plans/plan_display_name.dart`](api/app-dart/pages_settings_widgets_plans_plan_display_name_dart.md) — 0 classes/types, 3 functions
- [`pages/settings/widgets/plans/plans_hero.dart`](api/app-dart/pages_settings_widgets_plans_plans_hero_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/widgets/plans/promo_code_field.dart`](api/app-dart/pages_settings_widgets_plans_promo_code_field_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/widgets/plans/storefront_plans_content.dart`](api/app-dart/pages_settings_widgets_plans_storefront_plans_content_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/widgets/plans/training_data_option.dart`](api/app-dart/pages_settings_widgets_plans_training_data_option_dart.md) — 5 classes/types, 1 functions
- [`pages/settings/widgets/plans_sheet.dart`](api/app-dart/pages_settings_widgets_plans_sheet_dart.md) — 2 classes/types, 0 functions
- [`pages/settings/widgets/usage/usage_chart.dart`](api/app-dart/pages_settings_widgets_usage_usage_chart_dart.md) — 4 classes/types, 1 functions
- [`pages/settings/widgets/usage/usage_stat_tile.dart`](api/app-dart/pages_settings_widgets_usage_usage_stat_tile_dart.md) — 1 classes/types, 0 functions
- [`pages/settings/widgets/voice_profile_settings_section.dart`](api/app-dart/pages_settings_widgets_voice_profile_settings_section_dart.md) — 2 classes/types, 1 functions
- [`pages/settings/widgets/yearly_switch.dart`](api/app-dart/pages_settings_widgets_yearly_switch_dart.md) — 8 classes/types, 1 functions
- [`pages/settings/wrapped_2025_page.dart`](api/app-dart/pages_settings_wrapped_2025_page_dart.md) — 29 classes/types, 0 functions
- [`pages/settings/wrapped_2025_share_templates.dart`](api/app-dart/pages_settings_wrapped_2025_share_templates_dart.md) — 16 classes/types, 0 functions

### `phone_mic_interface.dart/`

- [`phone_mic_interface.dart`](api/app-dart/phone_mic_interface_dart.md) — 4 classes/types, 0 functions

### `pigeon_interfaces.dart/`

- [`pigeon_interfaces.dart`](api/app-dart/pigeon_interfaces_dart.md) — 13 classes/types, 0 functions

### `providers/`

- [`providers/action_items_provider.dart`](api/app-dart/providers_action_items_provider_dart.md) — 1 classes/types, 0 functions
- [`providers/announcement_provider.dart`](api/app-dart/providers_announcement_provider_dart.md) — 1 classes/types, 0 functions
- [`providers/app_provider.dart`](api/app-dart/providers_app_provider_dart.md) — 1 classes/types, 0 functions
- [`providers/appearance_provider.dart`](api/app-dart/providers_appearance_provider_dart.md) — 1 classes/types, 1 functions
- [`providers/auth_provider.dart`](api/app-dart/providers_auth_provider_dart.md) — 1 classes/types, 0 functions
- [`providers/base_provider.dart`](api/app-dart/providers_base_provider_dart.md) — 1 classes/types, 0 functions
- [`providers/capture_provider.dart`](api/app-dart/providers_capture_provider_dart.md) — 2 classes/types, 0 functions
- [`providers/chat_history_state.dart`](api/app-dart/providers_chat_history_state_dart.md) — 1 classes/types, 0 functions
- [`providers/connectivity_provider.dart`](api/app-dart/providers_connectivity_provider_dart.md) — 1 classes/types, 0 functions
- [`providers/conversation_home_fetch.dart`](api/app-dart/providers_conversation_home_fetch_dart.md) — 1 classes/types, 0 functions
- [`providers/conversation_processing.dart`](api/app-dart/providers_conversation_processing_dart.md) — 1 classes/types, 0 functions
- [`providers/conversation_provider.dart`](api/app-dart/providers_conversation_provider_dart.md) — 1 classes/types, 2 functions
- [`providers/conversation_task_presence_provider.dart`](api/app-dart/providers_conversation_task_presence_provider_dart.md) — 2 classes/types, 0 functions
- [`providers/conversation_visibility.dart`](api/app-dart/providers_conversation_visibility_dart.md) — 1 classes/types, 0 functions
- [`providers/conversations_v3_provider.dart`](api/app-dart/providers_conversations_v3_provider_dart.md) — 1 classes/types, 0 functions
- [`providers/dev_api_key_provider.dart`](api/app-dart/providers_dev_api_key_provider_dart.md) — 1 classes/types, 0 functions
- [`providers/developer_mode_provider.dart`](api/app-dart/providers_developer_mode_provider_dart.md) — 1 classes/types, 0 functions
- [`providers/device_onboarding_provider.dart`](api/app-dart/providers_device_onboarding_provider_dart.md) — 2 classes/types, 0 functions
- [`providers/device_provider.dart`](api/app-dart/providers_device_provider_dart.md) — 1 classes/types, 0 functions
- [`providers/episode_provider.dart`](api/app-dart/providers_episode_provider_dart.md) — 1 classes/types, 0 functions
- [`providers/folder_provider.dart`](api/app-dart/providers_folder_provider_dart.md) — 1 classes/types, 0 functions
- [`providers/goals_provider.dart`](api/app-dart/providers_goals_provider_dart.md) — 2 classes/types, 2 functions
- [`providers/home_feed_provider.dart`](api/app-dart/providers_home_feed_provider_dart.md) — 1 classes/types, 0 functions
- [`providers/home_provider.dart`](api/app-dart/providers_home_provider_dart.md) — 1 classes/types, 0 functions
- [`providers/integration_provider.dart`](api/app-dart/providers_integration_provider_dart.md) — 1 classes/types, 0 functions
- [`providers/local_recordings_provider.dart`](api/app-dart/providers_local_recordings_provider_dart.md) — 2 classes/types, 0 functions
- [`providers/locale_provider.dart`](api/app-dart/providers_locale_provider_dart.md) — 1 classes/types, 0 functions
- [`providers/mcp_provider.dart`](api/app-dart/providers_mcp_provider_dart.md) — 1 classes/types, 0 functions
- [`providers/memories_provider.dart`](api/app-dart/providers_memories_provider_dart.md) — 2 classes/types, 0 functions
- [`providers/memories_provider_deletion.dart`](api/app-dart/providers_memories_provider_deletion_dart.md) — 2 classes/types, 0 functions
- [`providers/memories_provider_loading.dart`](api/app-dart/providers_memories_provider_loading_dart.md) — 1 classes/types, 0 functions
- [`providers/message_provider.dart`](api/app-dart/providers_message_provider_dart.md) — 3 classes/types, 0 functions
- [`providers/messaging_channels_provider.dart`](api/app-dart/providers_messaging_channels_provider_dart.md) — 4 classes/types, 0 functions
- [`providers/native_link_reconciler.dart`](api/app-dart/providers_native_link_reconciler_dart.md) — 1 classes/types, 0 functions
- [`providers/onboarding_provider.dart`](api/app-dart/providers_onboarding_provider_dart.md) — 1 classes/types, 0 functions
- [`providers/people_provider.dart`](api/app-dart/providers_people_provider_dart.md) — 1 classes/types, 0 functions
- [`providers/phone_call_provider.dart`](api/app-dart/providers_phone_call_provider_dart.md) — 2 classes/types, 0 functions
- [`providers/review_provider.dart`](api/app-dart/providers_review_provider_dart.md) — 3 classes/types, 0 functions
- [`providers/speaker_tag_prompts_provider.dart`](api/app-dart/providers_speaker_tag_prompts_provider_dart.md) — 3 classes/types, 0 functions
- [`providers/sync_provider.dart`](api/app-dart/providers_sync_provider_dart.md) — 3 classes/types, 1 functions
- [`providers/task_integration_provider.dart`](api/app-dart/providers_task_integration_provider_dart.md) — 1 classes/types, 0 functions
- [`providers/task_suggestions_controller.dart`](api/app-dart/providers_task_suggestions_controller_dart.md) — 1 classes/types, 0 functions
- [`providers/transcription_pending_conversations.dart`](api/app-dart/providers_transcription_pending_conversations_dart.md) — 1 classes/types, 0 functions
- [`providers/usage_provider.dart`](api/app-dart/providers_usage_provider_dart.md) — 2 classes/types, 0 functions
- [`providers/user_provider.dart`](api/app-dart/providers_user_provider_dart.md) — 1 classes/types, 1 functions
- [`providers/voice_recorder_provider.dart`](api/app-dart/providers_voice_recorder_provider_dart.md) — 2 classes/types, 0 functions

### `services/`

- [`services/account_deletion_data.dart`](api/app-dart/services_account_deletion_data_dart.md) — 1 classes/types, 1 functions
- [`services/announcement_service.dart`](api/app-dart/services_announcement_service_dart.md) — 1 classes/types, 0 functions
- [`services/app_review_policy.dart`](api/app-dart/services_app_review_policy_dart.md) — 5 classes/types, 0 functions
- [`services/app_review_service.dart`](api/app-dart/services_app_review_service_dart.md) — 4 classes/types, 0 functions
- [`services/app_review_tuning.dart`](api/app-dart/services_app_review_tuning_dart.md) — 0 classes/types, 2 functions
- [`services/audio_download_service.dart`](api/app-dart/services_audio_download_service_dart.md) — 2 classes/types, 0 functions
- [`services/auth_service.dart`](api/app-dart/services_auth_service_dart.md) — 4 classes/types, 0 functions
- [`services/battery_widget_service.dart`](api/app-dart/services_battery_widget_service_dart.md) — 1 classes/types, 0 functions
- [`services/chat_video_sampler.dart`](api/app-dart/services_chat_video_sampler_dart.md) — 2 classes/types, 0 functions
- [`services/client_device_service.dart`](api/app-dart/services_client_device_service_dart.md) — 2 classes/types, 0 functions
- [`services/connectivity_service.dart`](api/app-dart/services_connectivity_service_dart.md) — 1 classes/types, 0 functions
- [`services/conversation_merge_journal.dart`](api/app-dart/services_conversation_merge_journal_dart.md) — 1 classes/types, 0 functions
- [`services/conversation_merge_watch.dart`](api/app-dart/services_conversation_merge_watch_dart.md) — 1 classes/types, 0 functions
- [`services/conversation_summary_stream.dart`](api/app-dart/services_conversation_summary_stream_dart.md) — 1 classes/types, 0 functions
- [`services/custom_stt_log_service.dart`](api/app-dart/services_custom_stt_log_service_dart.md) — 3 classes/types, 0 functions
- [`services/devices.dart`](api/app-dart/services_devices_dart.md) — 5 classes/types, 0 functions
- [`services/external_haptic_trigger.dart`](api/app-dart/services_external_haptic_trigger_dart.md) — 3 classes/types, 0 functions
- [`services/freemium_transcription_service.dart`](api/app-dart/services_freemium_transcription_service_dart.md) — 3 classes/types, 0 functions
- [`services/home_widgets_service.dart`](api/app-dart/services_home_widgets_service_dart.md) — 1 classes/types, 2 functions
- [`services/notifications.dart`](api/app-dart/services_notifications_dart.md) — 1 classes/types, 0 functions
- [`services/onboarding_sync_runtime.dart`](api/app-dart/services_onboarding_sync_runtime_dart.md) — 0 classes/types, 4 functions
- [`services/onboarding_sync_service.dart`](api/app-dart/services_onboarding_sync_service_dart.md) — 1 classes/types, 0 functions
- [`services/phone_call_service.dart`](api/app-dart/services_phone_call_service_dart.md) — 1 classes/types, 0 functions
- [`services/quick_actions_service.dart`](api/app-dart/services_quick_actions_service_dart.md) — 1 classes/types, 0 functions
- [`services/services.dart`](api/app-dart/services_services_dart.md) — 7 classes/types, 2 functions
- [`services/siri_integration.dart`](api/app-dart/services_siri_integration_dart.md) — 2 classes/types, 0 functions
- [`services/sockets.dart`](api/app-dart/services_sockets_dart.md) — 2 classes/types, 0 functions
- [`services/sync_health_watchdog.dart`](api/app-dart/services_sync_health_watchdog_dart.md) — 3 classes/types, 0 functions

### `services/account_cutover/`

- [`services/account_cutover/account_cutover_blocking_gate.dart`](api/app-dart/services_account_cutover_account_cutover_blocking_gate_dart.md) — 3 classes/types, 0 functions
- [`services/account_cutover/account_cutover_control.dart`](api/app-dart/services_account_cutover_account_cutover_control_dart.md) — 5 classes/types, 6 functions
- [`services/account_cutover/account_cutover_control_client.dart`](api/app-dart/services_account_cutover_account_cutover_control_client_dart.md) — 3 classes/types, 0 functions
- [`services/account_cutover/account_cutover_gate.dart`](api/app-dart/services_account_cutover_account_cutover_gate_dart.md) — 2 classes/types, 0 functions
- [`services/account_cutover/account_cutover_runtime.dart`](api/app-dart/services_account_cutover_account_cutover_runtime_dart.md) — 2 classes/types, 0 functions

### `services/agent_connect/`

- [`services/agent_connect/agent_connections.dart`](api/app-dart/services_agent_connect_agent_connections_dart.md) — 4 classes/types, 0 functions
- [`services/agent_connect/agent_prompts.dart`](api/app-dart/services_agent_connect_agent_prompts_dart.md) — 0 classes/types, 1 functions
- [`services/agent_connect/zkr_share.dart`](api/app-dart/services_agent_connect_zkr_share_dart.md) — 3 classes/types, 2 functions

### `services/audio_sources/`

- [`services/audio_sources/audio_source.dart`](api/app-dart/services_audio_sources_audio_source_dart.md) — 3 classes/types, 0 functions
- [`services/audio_sources/ble_device_source.dart`](api/app-dart/services_audio_sources_ble_device_source_dart.md) — 1 classes/types, 0 functions
- [`services/audio_sources/phone_mic_source.dart`](api/app-dart/services_audio_sources_phone_mic_source_dart.md) — 1 classes/types, 0 functions

### `services/auth/`

- [`services/auth/auth_token_result.dart`](api/app-dart/services_auth_auth_token_result_dart.md) — 10 classes/types, 0 functions

### `services/bridges/`

- [`services/bridges/apple_watch_bridge.dart`](api/app-dart/services_bridges_apple_watch_bridge_dart.md) — 1 classes/types, 0 functions
- [`services/bridges/ble_bridge.dart`](api/app-dart/services_bridges_ble_bridge_dart.md) — 1 classes/types, 0 functions
- [`services/bridges/live_activity_bridge.dart`](api/app-dart/services_bridges_live_activity_bridge_dart.md) — 1 classes/types, 0 functions
- [`services/bridges/rayban_meta_bridge.dart`](api/app-dart/services_bridges_rayban_meta_bridge_dart.md) — 1 classes/types, 0 functions

### `services/capture/`

- [`services/capture/calendar_capture_gap_monitor.dart`](api/app-dart/services_capture_calendar_capture_gap_monitor_dart.md) — 3 classes/types, 0 functions
- [`services/capture/capture_composition.dart`](api/app-dart/services_capture_capture_composition_dart.md) — 1 classes/types, 3 functions
- [`services/capture/capture_continuity_monitor.dart`](api/app-dart/services_capture_capture_continuity_monitor_dart.md) — 3 classes/types, 0 functions
- [`services/capture/capture_continuity_watch.dart`](api/app-dart/services_capture_capture_continuity_watch_dart.md) — 1 classes/types, 0 functions
- [`services/capture/capture_controller.dart`](api/app-dart/services_capture_capture_controller_dart.md) — 2 classes/types, 0 functions
- [`services/capture/capture_conversation_custody.dart`](api/app-dart/services_capture_capture_conversation_custody_dart.md) — 2 classes/types, 0 functions
- [`services/capture/capture_coordinator.dart`](api/app-dart/services_capture_capture_coordinator_dart.md) — 98 classes/types, 30 functions
- [`services/capture/capture_end.dart`](api/app-dart/services_capture_capture_end_dart.md) — 5 classes/types, 0 functions
- [`services/capture/capture_evidence_identity.dart`](api/app-dart/services_capture_capture_evidence_identity_dart.md) — 1 classes/types, 0 functions
- [`services/capture/capture_external_actions.dart`](api/app-dart/services_capture_capture_external_actions_dart.md) — 1 classes/types, 0 functions
- [`services/capture/capture_ingress_health.dart`](api/app-dart/services_capture_capture_ingress_health_dart.md) — 2 classes/types, 0 functions
- [`services/capture/capture_lifetime.dart`](api/app-dart/services_capture_capture_lifetime_dart.md) — 4 classes/types, 1 functions
- [`services/capture/capture_live_recovery.dart`](api/app-dart/services_capture_capture_live_recovery_dart.md) — 2 classes/types, 1 functions
- [`services/capture/capture_liveness_watchdog.dart`](api/app-dart/services_capture_capture_liveness_watchdog_dart.md) — 1 classes/types, 0 functions
- [`services/capture/capture_metrics_tracker.dart`](api/app-dart/services_capture_capture_metrics_tracker_dart.md) — 1 classes/types, 0 functions
- [`services/capture/capture_phone_discard.dart`](api/app-dart/services_capture_capture_phone_discard_dart.md) — 3 classes/types, 0 functions
- [`services/capture/capture_phone_discard_policy.dart`](api/app-dart/services_capture_capture_phone_discard_policy_dart.md) — 2 classes/types, 1 functions
- [`services/capture/capture_policy.dart`](api/app-dart/services_capture_capture_policy_dart.md) — 1 classes/types, 0 functions
- [`services/capture/capture_seams.dart`](api/app-dart/services_capture_capture_seams_dart.md) — 5 classes/types, 0 functions
- [`services/capture/capture_session_owner.dart`](api/app-dart/services_capture_capture_session_owner_dart.md) — 4 classes/types, 0 functions
- [`services/capture/capture_silence_policy.dart`](api/app-dart/services_capture_capture_silence_policy_dart.md) — 3 classes/types, 2 functions
- [`services/capture/capture_speaker_assignment.dart`](api/app-dart/services_capture_capture_speaker_assignment_dart.md) — 1 classes/types, 0 functions
- [`services/capture/capture_speaker_events.dart`](api/app-dart/services_capture_capture_speaker_events_dart.md) — 1 classes/types, 0 functions
- [`services/capture/capture_start_errors.dart`](api/app-dart/services_capture_capture_start_errors_dart.md) — 1 classes/types, 0 functions
- [`services/capture/capture_system_surface.dart`](api/app-dart/services_capture_capture_system_surface_dart.md) — 1 classes/types, 0 functions
- [`services/capture/capture_transcript_snapshot.dart`](api/app-dart/services_capture_capture_transcript_snapshot_dart.md) — 1 classes/types, 0 functions
- [`services/capture/capture_uplink_policy.dart`](api/app-dart/services_capture_capture_uplink_policy_dart.md) — 1 classes/types, 0 functions
- [`services/capture/capture_voice_questions.dart`](api/app-dart/services_capture_capture_voice_questions_dart.md) — 1 classes/types, 0 functions
- [`services/capture/capture_wedge_monitor.dart`](api/app-dart/services_capture_capture_wedge_monitor_dart.md) — 7 classes/types, 0 functions
- [`services/capture/conversation_location_capture.dart`](api/app-dart/services_capture_conversation_location_capture_dart.md) — 1 classes/types, 0 functions
- [`services/capture/conversation_source_for_device.dart`](api/app-dart/services_capture_conversation_source_for_device_dart.md) — 0 classes/types, 1 functions
- [`services/capture/device_mute_sync.dart`](api/app-dart/services_capture_device_mute_sync_dart.md) — 1 classes/types, 0 functions
- [`services/capture/empty_recording_notice.dart`](api/app-dart/services_capture_empty_recording_notice_dart.md) — 7 classes/types, 3 functions
- [`services/capture/finish_outcome.dart`](api/app-dart/services_capture_finish_outcome_dart.md) — 9 classes/types, 0 functions
- [`services/capture/free_tier_on_device_stt_flag.dart`](api/app-dart/services_capture_free_tier_on_device_stt_flag_dart.md) — 1 classes/types, 0 functions
- [`services/capture/freemium_threshold_tracker.dart`](api/app-dart/services_capture_freemium_threshold_tracker_dart.md) — 1 classes/types, 0 functions
- [`services/capture/live_finalize_gate.dart`](api/app-dart/services_capture_live_finalize_gate_dart.md) — 1 classes/types, 0 functions
- [`services/capture/live_held_audio_state.dart`](api/app-dart/services_capture_live_held_audio_state_dart.md) — 1 classes/types, 0 functions
- [`services/capture/local_segment_store.dart`](api/app-dart/services_capture_local_segment_store_dart.md) — 1 classes/types, 0 functions
- [`services/capture/native_batch_geolocation.dart`](api/app-dart/services_capture_native_batch_geolocation_dart.md) — 1 classes/types, 1 functions
- [`services/capture/on_device_stt_preparer.dart`](api/app-dart/services_capture_on_device_stt_preparer_dart.md) — 0 classes/types, 1 functions
- [`services/capture/optimistic_processing.dart`](api/app-dart/services_capture_optimistic_processing_dart.md) — 2 classes/types, 0 functions
- [`services/capture/phone_transcription_choice.dart`](api/app-dart/services_capture_phone_transcription_choice_dart.md) — 0 classes/types, 3 functions
- [`services/capture/recording_lifecycle_telemetry.dart`](api/app-dart/services_capture_recording_lifecycle_telemetry_dart.md) — 1 classes/types, 0 functions
- [`services/capture/scenarios/capture_scenario.dart`](api/app-dart/services_capture_scenarios_capture_scenario_dart.md) — 5 classes/types, 0 functions
- [`services/capture/scenarios/native_event_vector.dart`](api/app-dart/services_capture_scenarios_native_event_vector_dart.md) — 3 classes/types, 0 functions
- [`services/capture/speaker_suggestions.dart`](api/app-dart/services_capture_speaker_suggestions_dart.md) — 1 classes/types, 0 functions
- [`services/capture/stt_mode_resolver.dart`](api/app-dart/services_capture_stt_mode_resolver_dart.md) — 3 classes/types, 2 functions
- [`services/capture/transcription_allowance_cache.dart`](api/app-dart/services_capture_transcription_allowance_cache_dart.md) — 1 classes/types, 0 functions
- [`services/capture/uplink_silence_timer.dart`](api/app-dart/services_capture_uplink_silence_timer_dart.md) — 1 classes/types, 0 functions
- [`services/capture/watch_recording_receipt.dart`](api/app-dart/services_capture_watch_recording_receipt_dart.md) — 0 classes/types, 1 functions

### `services/dev_controls/`

- [`services/dev_controls/addressability.dart`](api/app-dart/services_dev_controls_addressability_dart.md) — 10 classes/types, 0 functions
- [`services/dev_controls/journey_faults.dart`](api/app-dart/services_dev_controls_journey_faults_dart.md) — 2 classes/types, 0 functions
- [`services/dev_controls/semantic_controls.dart`](api/app-dart/services_dev_controls_semantic_controls_dart.md) — 6 classes/types, 0 functions

### `services/device_tools/`

- [`services/device_tools/device_tool_dispatcher.dart`](api/app-dart/services_device_tools_device_tool_dispatcher_dart.md) — 2 classes/types, 0 functions
- [`services/device_tools/device_tool_surface.dart`](api/app-dart/services_device_tools_device_tool_surface_dart.md) — 3 classes/types, 0 functions

### `services/devices/`

- [`services/devices/bluetooth_readiness.dart`](api/app-dart/services_devices_bluetooth_readiness_dart.md) — 5 classes/types, 0 functions
- [`services/devices/charge_start_tracker.dart`](api/app-dart/services_devices_charge_start_tracker_dart.md) — 1 classes/types, 0 functions
- [`services/devices/connectors/apple_watch_connection.dart`](api/app-dart/services_devices_connectors_apple_watch_connection_dart.md) — 1 classes/types, 0 functions
- [`services/devices/connectors/bee_connection.dart`](api/app-dart/services_devices_connectors_bee_connection_dart.md) — 1 classes/types, 0 functions
- [`services/devices/connectors/custom_connection.dart`](api/app-dart/services_devices_connectors_custom_connection_dart.md) — 1 classes/types, 0 functions
- [`services/devices/connectors/device_connection.dart`](api/app-dart/services_devices_connectors_device_connection_dart.md) — 10 classes/types, 0 functions
- [`services/devices/connectors/fieldy_connection.dart`](api/app-dart/services_devices_connectors_fieldy_connection_dart.md) — 1 classes/types, 0 functions
- [`services/devices/connectors/friend_pendant_connection.dart`](api/app-dart/services_devices_connectors_friend_pendant_connection_dart.md) — 1 classes/types, 0 functions
- [`services/devices/connectors/limitless_clock_drift.dart`](api/app-dart/services_devices_connectors_limitless_clock_drift_dart.md) — 1 classes/types, 0 functions
- [`services/devices/connectors/limitless_connection.dart`](api/app-dart/services_devices_connectors_limitless_connection_dart.md) — 1 classes/types, 0 functions
- [`services/devices/connectors/limitless_realtime_health.dart`](api/app-dart/services_devices_connectors_limitless_realtime_health_dart.md) — 2 classes/types, 0 functions
- [`services/devices/connectors/omi_connection.dart`](api/app-dart/services_devices_connectors_omi_connection_dart.md) — 2 classes/types, 0 functions
- [`services/devices/connectors/omiglass_connection.dart`](api/app-dart/services_devices_connectors_omiglass_connection_dart.md) — 2 classes/types, 0 functions
- [`services/devices/connectors/plaud_connection.dart`](api/app-dart/services_devices_connectors_plaud_connection_dart.md) — 1 classes/types, 0 functions
- [`services/devices/connectors/rayban_meta_connection.dart`](api/app-dart/services_devices_connectors_rayban_meta_connection_dart.md) — 1 classes/types, 0 functions
- [`services/devices/discovery/apple_watch_discoverer.dart`](api/app-dart/services_devices_discovery_apple_watch_discoverer_dart.md) — 1 classes/types, 0 functions
- [`services/devices/discovery/device_discoverer.dart`](api/app-dart/services_devices_discovery_device_discoverer_dart.md) — 2 classes/types, 0 functions
- [`services/devices/discovery/device_locator.dart`](api/app-dart/services_devices_discovery_device_locator_dart.md) — 2 classes/types, 0 functions
- [`services/devices/discovery/native_bluetooth_discoverer.dart`](api/app-dart/services_devices_discovery_native_bluetooth_discoverer_dart.md) — 1 classes/types, 0 functions
- [`services/devices/discovery/rayban_meta_discoverer.dart`](api/app-dart/services_devices_discovery_rayban_meta_discoverer_dart.md) — 1 classes/types, 0 functions
- [`services/devices/fully_charged_alert_gate.dart`](api/app-dart/services_devices_fully_charged_alert_gate_dart.md) — 2 classes/types, 0 functions
- [`services/devices/models.dart`](api/app-dart/services_devices_models_dart.md) — 1 classes/types, 1 functions
- [`services/devices/pairing_failure.dart`](api/app-dart/services_devices_pairing_failure_dart.md) — 0 classes/types, 3 functions
- [`services/devices/ring_protocol.dart`](api/app-dart/services_devices_ring_protocol_dart.md) — 5 classes/types, 0 functions
- [`services/devices/saved_pendant_reconnect.dart`](api/app-dart/services_devices_saved_pendant_reconnect_dart.md) — 1 classes/types, 1 functions
- [`services/devices/transports/device_transport.dart`](api/app-dart/services_devices_transports_device_transport_dart.md) — 3 classes/types, 0 functions
- [`services/devices/transports/native_ble_transport.dart`](api/app-dart/services_devices_transports_native_ble_transport_dart.md) — 1 classes/types, 0 functions
- [`services/devices/transports/rayban_meta_transport.dart`](api/app-dart/services_devices_transports_rayban_meta_transport_dart.md) — 1 classes/types, 0 functions
- [`services/devices/transports/watch_transport.dart`](api/app-dart/services_devices_transports_watch_transport_dart.md) — 1 classes/types, 0 functions

### `services/experiments/`

- [`services/experiments/capture_end_marker.dart`](api/app-dart/services_experiments_capture_end_marker_dart.md) — 1 classes/types, 0 functions
- [`services/experiments/chat_apps_gate.dart`](api/app-dart/services_experiments_chat_apps_gate_dart.md) — 3 classes/types, 0 functions
- [`services/experiments/client_refactor_flags.dart`](api/app-dart/services_experiments_client_refactor_flags_dart.md) — 0 classes/types, 1 functions
- [`services/experiments/free_tier_on_device_stt_gate.dart`](api/app-dart/services_experiments_free_tier_on_device_stt_gate_dart.md) — 0 classes/types, 1 functions
- [`services/experiments/onboarding_variant_gate.dart`](api/app-dart/services_experiments_onboarding_variant_gate_dart.md) — 2 classes/types, 0 functions
- [`services/experiments/orphan_audio_reclaim.dart`](api/app-dart/services_experiments_orphan_audio_reclaim_dart.md) — 1 classes/types, 0 functions
- [`services/experiments/orphan_audio_recovery.dart`](api/app-dart/services_experiments_orphan_audio_recovery_dart.md) — 1 classes/types, 0 functions
- [`services/experiments/paywall_experiment.dart`](api/app-dart/services_experiments_paywall_experiment_dart.md) — 2 classes/types, 0 functions
- [`services/experiments/plan_storefront_gate.dart`](api/app-dart/services_experiments_plan_storefront_gate_dart.md) — 0 classes/types, 1 functions
- [`services/experiments/watch_copy_dedupe.dart`](api/app-dart/services_experiments_watch_copy_dedupe_dart.md) — 1 classes/types, 0 functions

### `services/integrations/`

- [`services/integrations/apple_health_service.dart`](api/app-dart/services_integrations_apple_health_service_dart.md) — 3 classes/types, 0 functions
- [`services/integrations/apple_reminders_service.dart`](api/app-dart/services_integrations_apple_reminders_service_dart.md) — 3 classes/types, 0 functions
- [`services/integrations/apple_reminders_sync_service.dart`](api/app-dart/services_integrations_apple_reminders_sync_service_dart.md) — 1 classes/types, 0 functions
- [`services/integrations/asana_service.dart`](api/app-dart/services_integrations_asana_service_dart.md) — 1 classes/types, 0 functions
- [`services/integrations/automatic_apple_reminders_export.dart`](api/app-dart/services_integrations_automatic_apple_reminders_export_dart.md) — 1 classes/types, 0 functions
- [`services/integrations/base_integration_service.dart`](api/app-dart/services_integrations_base_integration_service_dart.md) — 1 classes/types, 0 functions
- [`services/integrations/clickup_service.dart`](api/app-dart/services_integrations_clickup_service_dart.md) — 1 classes/types, 0 functions
- [`services/integrations/connection_read.dart`](api/app-dart/services_integrations_connection_read_dart.md) — 2 classes/types, 0 functions
- [`services/integrations/connection_wait.dart`](api/app-dart/services_integrations_connection_wait_dart.md) — 3 classes/types, 0 functions
- [`services/integrations/gmail_service.dart`](api/app-dart/services_integrations_gmail_service_dart.md) — 1 classes/types, 0 functions
- [`services/integrations/google_calendar_service.dart`](api/app-dart/services_integrations_google_calendar_service_dart.md) — 1 classes/types, 0 functions
- [`services/integrations/google_tasks_service.dart`](api/app-dart/services_integrations_google_tasks_service_dart.md) — 1 classes/types, 0 functions
- [`services/integrations/todoist_service.dart`](api/app-dart/services_integrations_todoist_service_dart.md) — 1 classes/types, 0 functions

### `services/live_preview/`

- [`services/live_preview/live_preview_composition.dart`](api/app-dart/services_live_preview_live_preview_composition_dart.md) — 0 classes/types, 2 functions
- [`services/live_preview/live_preview_controller.dart`](api/app-dart/services_live_preview_live_preview_controller_dart.md) — 4 classes/types, 0 functions
- [`services/live_preview/live_preview_coverage.dart`](api/app-dart/services_live_preview_live_preview_coverage_dart.md) — 2 classes/types, 0 functions
- [`services/live_preview/live_preview_engine.dart`](api/app-dart/services_live_preview_live_preview_engine_dart.md) — 7 classes/types, 0 functions
- [`services/live_preview/live_preview_notes.dart`](api/app-dart/services_live_preview_live_preview_notes_dart.md) — 2 classes/types, 1 functions
- [`services/live_preview/live_preview_telemetry.dart`](api/app-dart/services_live_preview_live_preview_telemetry_dart.md) — 2 classes/types, 0 functions
- [`services/live_preview/live_preview_word_budget.dart`](api/app-dart/services_live_preview_live_preview_word_budget_dart.md) — 0 classes/types, 3 functions
- [`services/live_preview/local_preview_admission.dart`](api/app-dart/services_live_preview_local_preview_admission_dart.md) — 6 classes/types, 0 functions
- [`services/live_preview/whisper_window_preview_engine.dart`](api/app-dart/services_live_preview_whisper_window_preview_engine_dart.md) — 2 classes/types, 0 functions

### `services/mic/`

- [`services/mic/mic_arbiter.dart`](api/app-dart/services_mic_mic_arbiter_dart.md) — 2 classes/types, 0 functions
- [`services/mic/native_mic_recorder_service.dart`](api/app-dart/services_mic_native_mic_recorder_service_dart.md) — 1 classes/types, 0 functions

### `services/notifications/`

- [`services/notifications/action_item_notification_handler.dart`](api/app-dart/services_notifications_action_item_notification_handler_dart.md) — 1 classes/types, 0 functions
- [`services/notifications/chat_answer_notification_handler.dart`](api/app-dart/services_notifications_chat_answer_notification_handler_dart.md) — 1 classes/types, 0 functions
- [`services/notifications/fcm_token_registration.dart`](api/app-dart/services_notifications_fcm_token_registration_dart.md) — 3 classes/types, 1 functions
- [`services/notifications/important_conversation_notification_handler.dart`](api/app-dart/services_notifications_important_conversation_notification_handler_dart.md) — 2 classes/types, 0 functions
- [`services/notifications/merge_notification_handler.dart`](api/app-dart/services_notifications_merge_notification_handler_dart.md) — 2 classes/types, 0 functions
- [`services/notifications/notification_interface.dart`](api/app-dart/services_notifications_notification_interface_dart.md) — 1 classes/types, 0 functions
- [`services/notifications/notification_service.dart`](api/app-dart/services_notifications_notification_service_dart.md) — 1 classes/types, 1 functions
- [`services/notifications/notification_service_fcm.dart`](api/app-dart/services_notifications_notification_service_fcm_dart.md) — 1 classes/types, 0 functions

### `services/on_device/`

- [`services/on_device/on_device_background.dart`](api/app-dart/services_on_device_on_device_background_dart.md) — 1 classes/types, 0 functions
- [`services/on_device/on_device_engine.dart`](api/app-dart/services_on_device_on_device_engine_dart.md) — 4 classes/types, 1 functions
- [`services/on_device/on_device_model.dart`](api/app-dart/services_on_device_on_device_model_dart.md) — 6 classes/types, 0 functions
- [`services/on_device/on_device_overflow_intake.dart`](api/app-dart/services_on_device_on_device_overflow_intake_dart.md) — 0 classes/types, 1 functions
- [`services/on_device/on_device_projection.dart`](api/app-dart/services_on_device_on_device_projection_dart.md) — 0 classes/types, 1 functions
- [`services/on_device/on_device_provenance.dart`](api/app-dart/services_on_device_on_device_provenance_dart.md) — 3 classes/types, 0 functions
- [`services/on_device/on_device_runner.dart`](api/app-dart/services_on_device_on_device_runner_dart.md) — 2 classes/types, 1 functions
- [`services/on_device/on_device_schedule_policy.dart`](api/app-dart/services_on_device_on_device_schedule_policy_dart.md) — 4 classes/types, 0 functions
- [`services/on_device/on_device_segment_snapshot.dart`](api/app-dart/services_on_device_on_device_segment_snapshot_dart.md) — 1 classes/types, 0 functions
- [`services/on_device/on_device_settings.dart`](api/app-dart/services_on_device_on_device_settings_dart.md) — 3 classes/types, 0 functions
- [`services/on_device/on_device_transcription_controller.dart`](api/app-dart/services_on_device_on_device_transcription_controller_dart.md) — 1 classes/types, 0 functions
- [`services/on_device/on_device_usage.dart`](api/app-dart/services_on_device_on_device_usage_dart.md) — 2 classes/types, 0 functions
- [`services/on_device/phone_power_source.dart`](api/app-dart/services_on_device_phone_power_source_dart.md) — 3 classes/types, 0 functions

### `services/pending_work/`

- [`services/pending_work/pending_work_store.dart`](api/app-dart/services_pending_work_pending_work_store_dart.md) — 1 classes/types, 0 functions

### `services/sockets/`

- [`services/sockets/apple_speech_readiness.dart`](api/app-dart/services_sockets_apple_speech_readiness_dart.md) — 1 classes/types, 0 functions
- [`services/sockets/composite_transcription_socket.dart`](api/app-dart/services_sockets_composite_transcription_socket_dart.md) — 3 classes/types, 0 functions
- [`services/sockets/listen_client_state.dart`](api/app-dart/services_sockets_listen_client_state_dart.md) — 2 classes/types, 0 functions
- [`services/sockets/local_stt_failure.dart`](api/app-dart/services_sockets_local_stt_failure_dart.md) — 1 classes/types, 0 functions
- [`services/sockets/on_device_apple_provider.dart`](api/app-dart/services_sockets_on_device_apple_provider_dart.md) — 1 classes/types, 0 functions
- [`services/sockets/on_device_transcript_quality_gate.dart`](api/app-dart/services_sockets_on_device_transcript_quality_gate_dart.md) — 1 classes/types, 0 functions
- [`services/sockets/on_device_whisper_provider.dart`](api/app-dart/services_sockets_on_device_whisper_provider_dart.md) — 1 classes/types, 0 functions
- [`services/sockets/pure_polling.dart`](api/app-dart/services_sockets_pure_polling_dart.md) — 4 classes/types, 0 functions
- [`services/sockets/pure_socket.dart`](api/app-dart/services_sockets_pure_socket_dart.md) — 5 classes/types, 0 functions
- [`services/sockets/pure_streaming_stt.dart`](api/app-dart/services_sockets_pure_streaming_stt_dart.md) — 5 classes/types, 0 functions
- [`services/sockets/transcription_polling_service.dart`](api/app-dart/services_sockets_transcription_polling_service_dart.md) — 3 classes/types, 0 functions
- [`services/sockets/transcription_service.dart`](api/app-dart/services_sockets_transcription_service_dart.md) — 6 classes/types, 0 functions

### `services/telemetry/`

- [`services/telemetry/client_telemetry.dart`](api/app-dart/services_telemetry_client_telemetry_dart.md) — 4 classes/types, 0 functions
- [`services/telemetry/client_telemetry_flags.dart`](api/app-dart/services_telemetry_client_telemetry_flags_dart.md) — 1 classes/types, 0 functions
- [`services/telemetry/client_telemetry_outbox.dart`](api/app-dart/services_telemetry_client_telemetry_outbox_dart.md) — 7 classes/types, 0 functions
- [`services/telemetry/client_telemetry_schema.dart`](api/app-dart/services_telemetry_client_telemetry_schema_dart.md) — 2 classes/types, 0 functions
- [`services/telemetry/client_telemetry_transport.dart`](api/app-dart/services_telemetry_client_telemetry_transport_dart.md) — 0 classes/types, 1 functions

### `services/voice_playback/`

- [`services/voice_playback/chat_reply_read_aloud.dart`](api/app-dart/services_voice_playback_chat_reply_read_aloud_dart.md) — 3 classes/types, 0 functions
- [`services/voice_playback/omi_voice_playback_service.dart`](api/app-dart/services_voice_playback_omi_voice_playback_service_dart.md) — 8 classes/types, 0 functions
- [`services/voice_playback/progressive_tts_audio_source.dart`](api/app-dart/services_voice_playback_progressive_tts_audio_source_dart.md) — 9 classes/types, 0 functions
- [`services/voice_playback/voice_output_route.dart`](api/app-dart/services_voice_playback_voice_output_route_dart.md) — 3 classes/types, 0 functions

### `services/wals/`

- [`services/wals/batch_ring_proof.dart`](api/app-dart/services_wals_batch_ring_proof_dart.md) — 1 classes/types, 0 functions
- [`services/wals/capture_committed_custody.dart`](api/app-dart/services_wals_capture_committed_custody_dart.md) — 1 classes/types, 0 functions
- [`services/wals/capture_committed_journal.dart`](api/app-dart/services_wals_capture_committed_journal_dart.md) — 1 classes/types, 0 functions
- [`services/wals/conversation_wal_snapshot.dart`](api/app-dart/services_wals_conversation_wal_snapshot_dart.md) — 2 classes/types, 0 functions
- [`services/wals/deleted_account_uids.dart`](api/app-dart/services_wals_deleted_account_uids_dart.md) — 0 classes/types, 2 functions
- [`services/wals/device_capture_clock.dart`](api/app-dart/services_wals_device_capture_clock_dart.md) — 0 classes/types, 1 functions
- [`services/wals/device_chunk_persistence.dart`](api/app-dart/services_wals_device_chunk_persistence_dart.md) — 1 classes/types, 0 functions
- [`services/wals/flash_page_wal_sync.dart`](api/app-dart/services_wals_flash_page_wal_sync_dart.md) — 1 classes/types, 0 functions
- [`services/wals/legacy_recording_owners.dart`](api/app-dart/services_wals_legacy_recording_owners_dart.md) — 1 classes/types, 0 functions
- [`services/wals/live_wal_receipt.dart`](api/app-dart/services_wals_live_wal_receipt_dart.md) — 2 classes/types, 0 functions
- [`services/wals/live_wal_receipt_replay.dart`](api/app-dart/services_wals_live_wal_receipt_replay_dart.md) — 1 classes/types, 0 functions
- [`services/wals/local_wal_sync.dart`](api/app-dart/services_wals_local_wal_sync_dart.md) — 1 classes/types, 0 functions
- [`services/wals/mobile_batch_buffer.dart`](api/app-dart/services_wals_mobile_batch_buffer_dart.md) — 1 classes/types, 0 functions
- [`services/wals/mobile_batch_vad.dart`](api/app-dart/services_wals_mobile_batch_vad_dart.md) — 1 classes/types, 0 functions
- [`services/wals/mobile_standard_batch.dart`](api/app-dart/services_wals_mobile_standard_batch_dart.md) — 1 classes/types, 0 functions
- [`services/wals/native_custody_diagnostics.dart`](api/app-dart/services_wals_native_custody_diagnostics_dart.md) — 0 classes/types, 1 functions
- [`services/wals/native_recording_intake.dart`](api/app-dart/services_wals_native_recording_intake_dart.md) — 1 classes/types, 2 functions
- [`services/wals/on_device_prepared_upload.dart`](api/app-dart/services_wals_on_device_prepared_upload_dart.md) — 1 classes/types, 0 functions
- [`services/wals/orphan_audio_classifier.dart`](api/app-dart/services_wals_orphan_audio_classifier_dart.md) — 4 classes/types, 2 functions
- [`services/wals/pendant_ring_custody.dart`](api/app-dart/services_wals_pendant_ring_custody_dart.md) — 11 classes/types, 2 functions
- [`services/wals/periodic_recording_sync.dart`](api/app-dart/services_wals_periodic_recording_sync_dart.md) — 1 classes/types, 0 functions
- [`services/wals/recording_inventory.dart`](api/app-dart/services_wals_recording_inventory_dart.md) — 3 classes/types, 3 functions
- [`services/wals/recording_inventory_sources.dart`](api/app-dart/services_wals_recording_inventory_sources_dart.md) — 1 classes/types, 6 functions
- [`services/wals/recording_transfer_coordinator.dart`](api/app-dart/services_wals_recording_transfer_coordinator_dart.md) — 3 classes/types, 0 functions
- [`services/wals/recording_wait_deferrals.dart`](api/app-dart/services_wals_recording_wait_deferrals_dart.md) — 1 classes/types, 0 functions
- [`services/wals/ring_custody_diagnostics.dart`](api/app-dart/services_wals_ring_custody_diagnostics_dart.md) — 5 classes/types, 0 functions
- [`services/wals/ring_custody_export.dart`](api/app-dart/services_wals_ring_custody_export_dart.md) — 0 classes/types, 1 functions
- [`services/wals/ring_drain_policy.dart`](api/app-dart/services_wals_ring_drain_policy_dart.md) — 0 classes/types, 1 functions
- [`services/wals/ring_storage_sync.dart`](api/app-dart/services_wals_ring_storage_sync_dart.md) — 2 classes/types, 0 functions
- [`services/wals/sdcard_wal_sync.dart`](api/app-dart/services_wals_sdcard_wal_sync_dart.md) — 1 classes/types, 0 functions
- [`services/wals/storage_sync.dart`](api/app-dart/services_wals_storage_sync_dart.md) — 1 classes/types, 0 functions
- [`services/wals/sync_job_policy.dart`](api/app-dart/services_wals_sync_job_policy_dart.md) — 1 classes/types, 1 functions
- [`services/wals/sync_job_poller.dart`](api/app-dart/services_wals_sync_job_poller_dart.md) — 4 classes/types, 0 functions
- [`services/wals/sync_rate_limit_reconciliation.dart`](api/app-dart/services_wals_sync_rate_limit_reconciliation_dart.md) — 0 classes/types, 2 functions
- [`services/wals/sync_rate_limiter.dart`](api/app-dart/services_wals_sync_rate_limiter_dart.md) — 2 classes/types, 0 functions
- [`services/wals/sync_reconciler.dart`](api/app-dart/services_wals_sync_reconciler_dart.md) — 1 classes/types, 0 functions
- [`services/wals/sync_transfer_keep_alive.dart`](api/app-dart/services_wals_sync_transfer_keep_alive_dart.md) — 1 classes/types, 0 functions
- [`services/wals/sync_upload_batch.dart`](api/app-dart/services_wals_sync_upload_batch_dart.md) — 0 classes/types, 8 functions
- [`services/wals/sync_upload_gate.dart`](api/app-dart/services_wals_sync_upload_gate_dart.md) — 4 classes/types, 0 functions
- [`services/wals/sync_wake_scope.dart`](api/app-dart/services_wals_sync_wake_scope_dart.md) — 1 classes/types, 0 functions
- [`services/wals/upload_trace.dart`](api/app-dart/services_wals_upload_trace_dart.md) — 1 classes/types, 0 functions
- [`services/wals/wal.dart`](api/app-dart/services_wals_wal_dart.md) — 9 classes/types, 3 functions
- [`services/wals/wal_account_purge.dart`](api/app-dart/services_wals_wal_account_purge_dart.md) — 1 classes/types, 0 functions
- [`services/wals/wal_backlog_telemetry.dart`](api/app-dart/services_wals_wal_backlog_telemetry_dart.md) — 1 classes/types, 0 functions
- [`services/wals/wal_derived_sync_views.dart`](api/app-dart/services_wals_wal_derived_sync_views_dart.md) — 1 classes/types, 0 functions
- [`services/wals/wal_derived_views.dart`](api/app-dart/services_wals_wal_derived_views_dart.md) — 3 classes/types, 2 functions
- [`services/wals/wal_discard.dart`](api/app-dart/services_wals_wal_discard_dart.md) — 1 classes/types, 0 functions
- [`services/wals/wal_evidence_runs.dart`](api/app-dart/services_wals_wal_evidence_runs_dart.md) — 0 classes/types, 5 functions
- [`services/wals/wal_frame_encoder.dart`](api/app-dart/services_wals_wal_frame_encoder_dart.md) — 0 classes/types, 2 functions
- [`services/wals/wal_index_inventory.dart`](api/app-dart/services_wals_wal_index_inventory_dart.md) — 3 classes/types, 0 functions
- [`services/wals/wal_index_persistence.dart`](api/app-dart/services_wals_wal_index_persistence_dart.md) — 1 classes/types, 0 functions
- [`services/wals/wal_interfaces.dart`](api/app-dart/services_wals_wal_interfaces_dart.md) — 12 classes/types, 0 functions
- [`services/wals/wal_job_reconciliation.dart`](api/app-dart/services_wals_wal_job_reconciliation_dart.md) — 1 classes/types, 0 functions
- [`services/wals/wal_orphan_reclaim.dart`](api/app-dart/services_wals_wal_orphan_reclaim_dart.md) — 1 classes/types, 0 functions
- [`services/wals/wal_orphan_recovery.dart`](api/app-dart/services_wals_wal_orphan_recovery_dart.md) — 1 classes/types, 1 functions
- [`services/wals/wal_policy.dart`](api/app-dart/services_wals_wal_policy_dart.md) — 7 classes/types, 4 functions
- [`services/wals/wal_service.dart`](api/app-dart/services_wals_wal_service_dart.md) — 1 classes/types, 0 functions
- [`services/wals/wal_syncs.dart`](api/app-dart/services_wals_wal_syncs_dart.md) — 1 classes/types, 0 functions
- [`services/wals/watch_live_coverage.dart`](api/app-dart/services_wals_watch_live_coverage_dart.md) — 1 classes/types, 0 functions

### `siri_interface.dart/`

- [`siri_interface.dart`](api/app-dart/siri_interface_dart.md) — 8 classes/types, 0 functions

### `startup/`

- [`startup/boot_crash_handlers.dart`](api/app-dart/startup_boot_crash_handlers_dart.md) — 1 classes/types, 0 functions
- [`startup/boot_journal.dart`](api/app-dart/startup_boot_journal_dart.md) — 1 classes/types, 0 functions
- [`startup/boot_recovery.dart`](api/app-dart/startup_boot_recovery_dart.md) — 1 classes/types, 0 functions
- [`startup/boot_recovery_app.dart`](api/app-dart/startup_boot_recovery_app_dart.md) — 1 classes/types, 0 functions
- [`startup/startup_error_router.dart`](api/app-dart/startup_startup_error_router_dart.md) — 1 classes/types, 0 functions

### `startup_failure_app.dart/`

- [`startup_failure_app.dart`](api/app-dart/startup_failure_app_dart.md) — 6 classes/types, 0 functions

### `thoth/`

- [`thoth/buds_link.dart`](api/app-dart/thoth_buds_link_dart.md) — 1 classes/types, 0 functions
- [`thoth/companion_route.dart`](api/app-dart/thoth_companion_route_dart.md) — 1 classes/types, 0 functions
- [`thoth/files_client.dart`](api/app-dart/thoth_files_client_dart.md) — 7 classes/types, 0 functions
- [`thoth/fleet.dart`](api/app-dart/thoth_fleet_dart.md) — 4 classes/types, 1 functions
- [`thoth/fleet_pill.dart`](api/app-dart/thoth_fleet_pill_dart.md) — 6 classes/types, 3 functions
- [`thoth/imu_forwarder.dart`](api/app-dart/thoth_imu_forwarder_dart.md) — 1 classes/types, 0 functions
- [`thoth/imu_outbox.dart`](api/app-dart/thoth_imu_outbox_dart.md) — 1 classes/types, 0 functions
- [`thoth/room_ble.dart`](api/app-dart/thoth_room_ble_dart.md) — 1 classes/types, 0 functions
- [`thoth/room_client.dart`](api/app-dart/thoth_room_client_dart.md) — 4 classes/types, 0 functions
- [`thoth/room_provider.dart`](api/app-dart/thoth_room_provider_dart.md) — 1 classes/types, 0 functions
- [`thoth/saved_ble_peers.dart`](api/app-dart/thoth_saved_ble_peers_dart.md) — 1 classes/types, 0 functions
- [`thoth/thoth_gateway.dart`](api/app-dart/thoth_thoth_gateway_dart.md) — 1 classes/types, 0 functions
- [`thoth/voice_turn_service.dart`](api/app-dart/thoth_voice_turn_service_dart.md) — 2 classes/types, 0 functions
- [`thoth/watch_calibration.dart`](api/app-dart/thoth_watch_calibration_dart.md) — 7 classes/types, 0 functions
- [`thoth/watch_dfu.dart`](api/app-dart/thoth_watch_dfu_dart.md) — 1 classes/types, 0 functions
- [`thoth/watch_link.dart`](api/app-dart/thoth_watch_link_dart.md) — 1 classes/types, 0 functions

### `thoth/integrations/`

- [`thoth/integrations/google.dart`](api/app-dart/thoth_integrations_google_dart.md) — 1 classes/types, 0 functions

### `thoth/pages/`

- [`thoth/pages/activity_timeline_page.dart`](api/app-dart/thoth_pages_activity_timeline_page_dart.md) — 9 classes/types, 4 functions
- [`thoth/pages/calibration_page.dart`](api/app-dart/thoth_pages_calibration_page_dart.md) — 3 classes/types, 1 functions
- [`thoth/pages/companion_page.dart`](api/app-dart/thoth_pages_companion_page_dart.md) — 2 classes/types, 0 functions
- [`thoth/pages/digital_context_page.dart`](api/app-dart/thoth_pages_digital_context_page_dart.md) — 4 classes/types, 1 functions
- [`thoth/pages/drive_connect_page.dart`](api/app-dart/thoth_pages_drive_connect_page_dart.md) — 2 classes/types, 0 functions
- [`thoth/pages/earbuds_page.dart`](api/app-dart/thoth_pages_earbuds_page_dart.md) — 2 classes/types, 0 functions
- [`thoth/pages/edge_timeline_home.dart`](api/app-dart/thoth_pages_edge_timeline_home_dart.md) — 2 classes/types, 0 functions
- [`thoth/pages/files_page.dart`](api/app-dart/thoth_pages_files_page_dart.md) — 3 classes/types, 3 functions
- [`thoth/pages/fs_browser.dart`](api/app-dart/thoth_pages_fs_browser_dart.md) — 2 classes/types, 0 functions
- [`thoth/pages/integrations_card.dart`](api/app-dart/thoth_pages_integrations_card_dart.md) — 2 classes/types, 0 functions
- [`thoth/pages/local_file_task_page.dart`](api/app-dart/thoth_pages_local_file_task_page_dart.md) — 8 classes/types, 1 functions
- [`thoth/pages/necklace_page.dart`](api/app-dart/thoth_pages_necklace_page_dart.md) — 2 classes/types, 0 functions
- [`thoth/pages/notes_page.dart`](api/app-dart/thoth_pages_notes_page_dart.md) — 5 classes/types, 0 functions
- [`thoth/pages/room1_device_page.dart`](api/app-dart/thoth_pages_room1_device_page_dart.md) — 2 classes/types, 0 functions
- [`thoth/pages/room_layout_page.dart`](api/app-dart/thoth_pages_room_layout_page_dart.md) — 5 classes/types, 2 functions
- [`thoth/pages/room_page.dart`](api/app-dart/thoth_pages_room_page_dart.md) — 17 classes/types, 0 functions
- [`thoth/pages/tasks_page.dart`](api/app-dart/thoth_pages_tasks_page_dart.md) — 4 classes/types, 0 functions
- [`thoth/pages/watch_imu_diagnostics_page.dart`](api/app-dart/thoth_pages_watch_imu_diagnostics_page_dart.md) — 3 classes/types, 0 functions
- [`thoth/pages/watch_page.dart`](api/app-dart/thoth_pages_watch_page_dart.md) — 2 classes/types, 0 functions
- [`thoth/pages/wearable_setup_page.dart`](api/app-dart/thoth_pages_wearable_setup_page_dart.md) — 3 classes/types, 0 functions
- [`thoth/pages/wearables_page.dart`](api/app-dart/thoth_pages_wearables_page_dart.md) — 3 classes/types, 0 functions

### `thoth/widgets/`

- [`thoth/widgets/echarts_timeline.dart`](api/app-dart/thoth_widgets_echarts_timeline_dart.md) — 2 classes/types, 0 functions
- [`thoth/widgets/thoth_presence.dart`](api/app-dart/thoth_widgets_thoth_presence_dart.md) — 2 classes/types, 0 functions

### `ui/`

- [`ui/omi_theme.dart`](api/app-dart/ui_omi_theme_dart.md) — 0 classes/types, 1 functions
- [`ui/omi_tokens.dart`](api/app-dart/ui_omi_tokens_dart.md) — 2 classes/types, 0 functions

### `ui/components/`

- [`ui/components/local_stt_recovery_notice.dart`](api/app-dart/ui_components_local_stt_recovery_notice_dart.md) — 2 classes/types, 0 functions
- [`ui/components/omi_button.dart`](api/app-dart/ui_components_omi_button_dart.md) — 5 classes/types, 0 functions
- [`ui/components/omi_cross_fade.dart`](api/app-dart/ui_components_omi_cross_fade_dart.md) — 2 classes/types, 0 functions
- [`ui/components/omi_date_filter_chip.dart`](api/app-dart/ui_components_omi_date_filter_chip_dart.md) — 1 classes/types, 0 functions
- [`ui/components/omi_edit_sheet.dart`](api/app-dart/ui_components_omi_edit_sheet_dart.md) — 3 classes/types, 1 functions
- [`ui/components/omi_filter_chip.dart`](api/app-dart/ui_components_omi_filter_chip_dart.md) — 1 classes/types, 0 functions
- [`ui/components/omi_icon_button.dart`](api/app-dart/ui_components_omi_icon_button_dart.md) — 1 classes/types, 0 functions
- [`ui/components/omi_level_meter.dart`](api/app-dart/ui_components_omi_level_meter_dart.md) — 2 classes/types, 0 functions
- [`ui/components/omi_live_indicators.dart`](api/app-dart/ui_components_omi_live_indicators_dart.md) — 10 classes/types, 0 functions
- [`ui/components/omi_load_more_failed.dart`](api/app-dart/ui_components_omi_load_more_failed_dart.md) — 2 classes/types, 0 functions
- [`ui/components/omi_locked_preview.dart`](api/app-dart/ui_components_omi_locked_preview_dart.md) — 1 classes/types, 0 functions
- [`ui/components/omi_nav_buttons.dart`](api/app-dart/ui_components_omi_nav_buttons_dart.md) — 2 classes/types, 0 functions
- [`ui/components/omi_page_states.dart`](api/app-dart/ui_components_omi_page_states_dart.md) — 4 classes/types, 0 functions
- [`ui/components/omi_partial_notice.dart`](api/app-dart/ui_components_omi_partial_notice_dart.md) — 1 classes/types, 0 functions
- [`ui/components/omi_permission_row.dart`](api/app-dart/ui_components_omi_permission_row_dart.md) — 2 classes/types, 0 functions
- [`ui/components/omi_row_menu.dart`](api/app-dart/ui_components_omi_row_menu_dart.md) — 2 classes/types, 0 functions
- [`ui/components/omi_search_field.dart`](api/app-dart/ui_components_omi_search_field_dart.md) — 2 classes/types, 0 functions
- [`ui/components/omi_settings.dart`](api/app-dart/ui_components_omi_settings_dart.md) — 4 classes/types, 0 functions
- [`ui/components/omi_sheet.dart`](api/app-dart/ui_components_omi_sheet_dart.md) — 2 classes/types, 0 functions
- [`ui/components/omi_spinner.dart`](api/app-dart/ui_components_omi_spinner_dart.md) — 2 classes/types, 0 functions

### `ui/feedback/`

- [`ui/feedback/omi_clipboard.dart`](api/app-dart/ui_feedback_omi_clipboard_dart.md) — 0 classes/types, 1 functions
- [`ui/feedback/omi_dialogs.dart`](api/app-dart/ui_feedback_omi_dialogs_dart.md) — 11 classes/types, 1 functions
- [`ui/feedback/omi_feedback.dart`](api/app-dart/ui_feedback_omi_feedback_dart.md) — 2 classes/types, 0 functions
- [`ui/feedback/omi_missing_target.dart`](api/app-dart/ui_feedback_omi_missing_target_dart.md) — 1 classes/types, 0 functions

### `ui/format/`

- [`ui/format/diarization_label.dart`](api/app-dart/ui_format_diarization_label_dart.md) — 1 classes/types, 0 functions
- [`ui/format/omi_date_format.dart`](api/app-dart/ui_format_omi_date_format_dart.md) — 1 classes/types, 0 functions
- [`ui/format/omi_duration.dart`](api/app-dart/ui_format_omi_duration_dart.md) — 0 classes/types, 4 functions
- [`ui/format/speaker_names.dart`](api/app-dart/ui_format_speaker_names_dart.md) — 1 classes/types, 0 functions

### `ui/navigation/`

- [`ui/navigation/omi_edge_swipe.dart`](api/app-dart/ui_navigation_omi_edge_swipe_dart.md) — 1 classes/types, 0 functions

### `ui/prompts/`

- [`ui/prompts/prompt_queue.dart`](api/app-dart/ui_prompts_prompt_queue_dart.md) — 2 classes/types, 0 functions

### `utils/`

- [`utils/app_channel.dart`](api/app-dart/utils_app_channel_dart.md) — 1 classes/types, 1 functions
- [`utils/app_localizations_helper.dart`](api/app-dart/utils_app_localizations_helper_dart.md) — 5 classes/types, 0 functions
- [`utils/audio_player_utils.dart`](api/app-dart/utils_audio_player_utils_dart.md) — 1 classes/types, 0 functions
- [`utils/batch_recording.dart`](api/app-dart/utils_batch_recording_dart.md) — 2 classes/types, 0 functions
- [`utils/billing_price.dart`](api/app-dart/utils_billing_price_dart.md) — 0 classes/types, 1 functions
- [`utils/build_provenance.dart`](api/app-dart/utils_build_provenance_dart.md) — 1 classes/types, 0 functions
- [`utils/cancel_pending_purchase.dart`](api/app-dart/utils_cancel_pending_purchase_dart.md) — 1 classes/types, 1 functions
- [`utils/conversation_cache_decode.dart`](api/app-dart/utils_conversation_cache_decode_dart.md) — 0 classes/types, 1 functions
- [`utils/conversation_sync_utils.dart`](api/app-dart/utils_conversation_sync_utils_dart.md) — 1 classes/types, 0 functions
- [`utils/daily_summary_journey.dart`](api/app-dart/utils_daily_summary_journey_dart.md) — 1 classes/types, 2 functions
- [`utils/debug_log_manager.dart`](api/app-dart/utils_debug_log_manager_dart.md) — 1 classes/types, 0 functions
- [`utils/device.dart`](api/app-dart/utils_device_dart.md) — 2 classes/types, 0 functions
- [`utils/enums.dart`](api/app-dart/utils_enums_dart.md) — 1 classes/types, 0 functions
- [`utils/environment_detector.dart`](api/app-dart/utils_environment_detector_dart.md) — 1 classes/types, 0 functions
- [`utils/error_message.dart`](api/app-dart/utils_error_message_dart.md) — 0 classes/types, 2 functions
- [`utils/file.dart`](api/app-dart/utils_file_dart.md) — 1 classes/types, 0 functions
- [`utils/firmware_install_verification.dart`](api/app-dart/utils_firmware_install_verification_dart.md) — 2 classes/types, 0 functions
- [`utils/firmware_update_build_policy.dart`](api/app-dart/utils_firmware_update_build_policy_dart.md) — 1 classes/types, 0 functions
- [`utils/firmware_update_check_session.dart`](api/app-dart/utils_firmware_update_check_session_dart.md) — 2 classes/types, 0 functions
- [`utils/firmware_update_prompt_coordinator.dart`](api/app-dart/utils_firmware_update_prompt_coordinator_dart.md) — 3 classes/types, 0 functions
- [`utils/hard_secret_detector.dart`](api/app-dart/utils_hard_secret_detector_dart.md) — 2 classes/types, 0 functions
- [`utils/jwt_expiry.dart`](api/app-dart/utils_jwt_expiry_dart.md) — 0 classes/types, 1 functions
- [`utils/l10n_extensions.dart`](api/app-dart/utils_l10n_extensions_dart.md) — 1 classes/types, 0 functions
- [`utils/live_start_anchor.dart`](api/app-dart/utils_live_start_anchor_dart.md) — 1 classes/types, 0 functions
- [`utils/local_day_rollover.dart`](api/app-dart/utils_local_day_rollover_dart.md) — 1 classes/types, 0 functions
- [`utils/logger.dart`](api/app-dart/utils_logger_dart.md) — 3 classes/types, 0 functions
- [`utils/mcp_config.dart`](api/app-dart/utils_mcp_config_dart.md) — 1 classes/types, 0 functions
- [`utils/memory_graph_identity.dart`](api/app-dart/utils_memory_graph_identity_dart.md) — 0 classes/types, 2 functions
- [`utils/mutex.dart`](api/app-dart/utils_mutex_dart.md) — 1 classes/types, 0 functions
- [`utils/note_citations.dart`](api/app-dart/utils_note_citations_dart.md) — 1 classes/types, 10 functions
- [`utils/notification_channel_strings.dart`](api/app-dart/utils_notification_channel_strings_dart.md) — 1 classes/types, 0 functions
- [`utils/phone_number_input.dart`](api/app-dart/utils_phone_number_input_dart.md) — 1 classes/types, 2 functions
- [`utils/plan_pricing.dart`](api/app-dart/utils_plan_pricing_dart.md) — 0 classes/types, 3 functions
- [`utils/share_links.dart`](api/app-dart/utils_share_links_dart.md) — 0 classes/types, 4 functions
- [`utils/share_sheet.dart`](api/app-dart/utils_share_sheet_dart.md) — 0 classes/types, 1 functions
- [`utils/speech_profile_enroll_events.dart`](api/app-dart/utils_speech_profile_enroll_events_dart.md) — 1 classes/types, 1 functions
- [`utils/sync_confirmation.dart`](api/app-dart/utils_sync_confirmation_dart.md) — 0 classes/types, 1 functions
- [`utils/transcript_hash.dart`](api/app-dart/utils_transcript_hash_dart.md) — 1 classes/types, 8 functions
- [`utils/ui_guidelines.dart`](api/app-dart/utils_ui_guidelines_dart.md) — 2 classes/types, 0 functions
- [`utils/wal_file_manager.dart`](api/app-dart/utils_wal_file_manager_dart.md) — 2 classes/types, 0 functions
- [`utils/wal_index_row.dart`](api/app-dart/utils_wal_index_row_dart.md) — 0 classes/types, 1 functions
- [`utils/wal_index_worker.dart`](api/app-dart/utils_wal_index_worker_dart.md) — 1 classes/types, 1 functions
- [`utils/wal_sync_upload.dart`](api/app-dart/utils_wal_sync_upload_dart.md) — 0 classes/types, 2 functions
- [`utils/waveform_utils.dart`](api/app-dart/utils_waveform_utils_dart.md) — 2 classes/types, 0 functions

### `utils/alerts/`

- [`utils/alerts/app_dialog.dart`](api/app-dart/utils_alerts_app_dialog_dart.md) — 1 classes/types, 0 functions
- [`utils/alerts/app_snackbar.dart`](api/app-dart/utils_alerts_app_snackbar_dart.md) — 1 classes/types, 0 functions

### `utils/analytics/`

- [`utils/analytics/adapters/posthog_adapter.dart`](api/app-dart/utils_analytics_adapters_posthog_adapter_dart.md) — 0 classes/types, 13 functions
- [`utils/analytics/analytics_adapter.dart`](api/app-dart/utils_analytics_analytics_adapter_dart.md) — 1 classes/types, 0 functions
- [`utils/analytics/analytics_flag_reader.dart`](api/app-dart/utils_analytics_analytics_flag_reader_dart.md) — 1 classes/types, 0 functions
- [`utils/analytics/analytics_manager.dart`](api/app-dart/utils_analytics_analytics_manager_dart.md) — 3 classes/types, 3 functions
- [`utils/analytics/app_session_telemetry.dart`](api/app-dart/utils_analytics_app_session_telemetry_dart.md) — 2 classes/types, 0 functions
- [`utils/analytics/background_checkpoint_store.dart`](api/app-dart/utils_analytics_background_checkpoint_store_dart.md) — 1 classes/types, 0 functions
- [`utils/analytics/background_resource_telemetry.dart`](api/app-dart/utils_analytics_background_resource_telemetry_dart.md) — 4 classes/types, 2 functions
- [`utils/analytics/chat_apps_analytics.dart`](api/app-dart/utils_analytics_chat_apps_analytics_dart.md) — 0 classes/types, 3 functions
- [`utils/analytics/device_health_telemetry.dart`](api/app-dart/utils_analytics_device_health_telemetry_dart.md) — 2 classes/types, 0 functions
- [`utils/analytics/firmware_update_telemetry.dart`](api/app-dart/utils_analytics_firmware_update_telemetry_dart.md) — 1 classes/types, 0 functions
- [`utils/analytics/intercom.dart`](api/app-dart/utils_analytics_intercom_dart.md) — 1 classes/types, 0 functions
- [`utils/analytics/lag_recorder.dart`](api/app-dart/utils_analytics_lag_recorder_dart.md) — 5 classes/types, 0 functions
- [`utils/analytics/lag_work_registry.dart`](api/app-dart/utils_analytics_lag_work_registry_dart.md) — 2 classes/types, 0 functions
- [`utils/analytics/mobile_performance_telemetry.dart`](api/app-dart/utils_analytics_mobile_performance_telemetry_dart.md) — 1 classes/types, 0 functions
- [`utils/analytics/phone_battery_sample_telemetry.dart`](api/app-dart/utils_analytics_phone_battery_sample_telemetry_dart.md) — 2 classes/types, 0 functions
- [`utils/analytics/product_telemetry.dart`](api/app-dart/utils_analytics_product_telemetry_dart.md) — 7 classes/types, 0 functions
- [`utils/analytics/rage_click_context_tracker.dart`](api/app-dart/utils_analytics_rage_click_context_tracker_dart.md) — 2 classes/types, 5 functions
- [`utils/analytics/registry/event_context.dart`](api/app-dart/utils_analytics_registry_event_context_dart.md) — 2 classes/types, 0 functions
- [`utils/analytics/registry/events.g.dart`](api/app-dart/utils_analytics_registry_events_g_dart.md) — 371 classes/types, 0 functions
- [`utils/analytics/registry/typed_events.dart`](api/app-dart/utils_analytics_registry_typed_events_dart.md) — 2 classes/types, 0 functions
- [`utils/analytics/session_replay.dart`](api/app-dart/utils_analytics_session_replay_dart.md) — 3 classes/types, 0 functions

### `utils/audio/`

- [`utils/audio/audio_timeline_mapper.dart`](api/app-dart/utils_audio_audio_timeline_mapper_dart.md) — 2 classes/types, 0 functions
- [`utils/audio/audio_transcoder.dart`](api/app-dart/utils_audio_audio_transcoder_dart.md) — 9 classes/types, 1 functions
- [`utils/audio/background_location_cadence.dart`](api/app-dart/utils_audio_background_location_cadence_dart.md) — 1 classes/types, 0 functions
- [`utils/audio/conversation_playback_controller.dart`](api/app-dart/utils_audio_conversation_playback_controller_dart.md) — 1 classes/types, 0 functions
- [`utils/audio/foreground.dart`](api/app-dart/utils_audio_foreground_dart.md) — 2 classes/types, 1 functions
- [`utils/audio/wal_wav_worker.dart`](api/app-dart/utils_audio_wal_wav_worker_dart.md) — 3 classes/types, 5 functions
- [`utils/audio/wav_bytes.dart`](api/app-dart/utils_audio_wav_bytes_dart.md) — 4 classes/types, 0 functions
- [`utils/audio/wav_combiner.dart`](api/app-dart/utils_audio_wav_combiner_dart.md) — 2 classes/types, 0 functions
- [`utils/audio/whisper_pcm.dart`](api/app-dart/utils_audio_whisper_pcm_dart.md) — 1 classes/types, 0 functions

### `utils/auth/`

- [`utils/auth/clear_user_state.dart`](api/app-dart/utils_auth_clear_user_state_dart.md) — 0 classes/types, 1 functions
- [`utils/auth/finish_account_deletion.dart`](api/app-dart/utils_auth_finish_account_deletion_dart.md) — 0 classes/types, 1 functions
- [`utils/auth/sign_in_failure.dart`](api/app-dart/utils_auth_sign_in_failure_dart.md) — 1 classes/types, 5 functions

### `utils/conversations/`

- [`utils/conversations/capture_groups.dart`](api/app-dart/utils_conversations_capture_groups_dart.md) — 1 classes/types, 5 functions
- [`utils/conversations/conversation_title.dart`](api/app-dart/utils_conversations_conversation_title_dart.md) — 1 classes/types, 2 functions
- [`utils/conversations/date_query.dart`](api/app-dart/utils_conversations_date_query_dart.md) — 2 classes/types, 2 functions

### `utils/debugging/`

- [`utils/debugging/crashlytics_manager.dart`](api/app-dart/utils_debugging_crashlytics_manager_dart.md) — 1 classes/types, 0 functions

### `utils/folders/`

- [`utils/folders/folder_icon_mapper.dart`](api/app-dart/utils_folders_folder_icon_mapper_dart.md) — 0 classes/types, 1 functions

### `utils/image/`

- [`utils/image/image_utils.dart`](api/app-dart/utils_image_image_utils_dart.md) — 0 classes/types, 1 functions

### `utils/manifest/`

- [`utils/manifest/manifest.dart`](api/app-dart/utils_manifest_manifest_dart.md) — 2 classes/types, 0 functions

### `utils/other/`

- [`utils/other/debouncer.dart`](api/app-dart/utils_other_debouncer_dart.md) — 1 classes/types, 0 functions
- [`utils/other/string_utils.dart`](api/app-dart/utils_other_string_utils_dart.md) — 0 classes/types, 5 functions
- [`utils/other/temp.dart`](api/app-dart/utils_other_temp_dart.md) — 0 classes/types, 1 functions
- [`utils/other/validators.dart`](api/app-dart/utils_other_validators_dart.md) — 0 classes/types, 4 functions

### `utils/platform/`

- [`utils/platform/platform_manager.dart`](api/app-dart/utils_platform_platform_manager_dart.md) — 1 classes/types, 0 functions
- [`utils/platform/platform_service.dart`](api/app-dart/utils_platform_platform_service_dart.md) — 1 classes/types, 0 functions

### `utils/responsive/`

- [`utils/responsive/responsive_helper.dart`](api/app-dart/utils_responsive_responsive_helper_dart.md) — 1 classes/types, 0 functions

### `utils/sync/`

- [`utils/sync/offline_processing_display.dart`](api/app-dart/utils_sync_offline_processing_display_dart.md) — 1 classes/types, 0 functions
- [`utils/sync/offline_sync_amounts.dart`](api/app-dart/utils_sync_offline_sync_amounts_dart.md) — 4 classes/types, 2 functions

### `widgets/`

- [`widgets/app_review_prompt.dart`](api/app-dart/widgets_app_review_prompt_dart.md) — 2 classes/types, 0 functions
- [`widgets/apple_watch_setup_bottom_sheet.dart`](api/app-dart/widgets_apple_watch_setup_bottom_sheet_dart.md) — 2 classes/types, 0 functions
- [`widgets/bluetooth_guidance_listener.dart`](api/app-dart/widgets_bluetooth_guidance_listener_dart.md) — 2 classes/types, 0 functions
- [`widgets/capture_sources.dart`](api/app-dart/widgets_capture_sources_dart.md) — 2 classes/types, 2 functions
- [`widgets/confirmation_dialog.dart`](api/app-dart/widgets_confirmation_dialog_dart.md) — 2 classes/types, 0 functions
- [`widgets/connection_guide_sheet.dart`](api/app-dart/widgets_connection_guide_sheet_dart.md) — 1 classes/types, 0 functions
- [`widgets/conversation_bottom_bar.dart`](api/app-dart/widgets_conversation_bottom_bar_dart.md) — 8 classes/types, 0 functions
- [`widgets/conversation_photo_image.dart`](api/app-dart/widgets_conversation_photo_image_dart.md) — 3 classes/types, 2 functions
- [`widgets/device_pairing_sheet.dart`](api/app-dart/widgets_device_pairing_sheet_dart.md) — 1 classes/types, 0 functions
- [`widgets/device_widget.dart`](api/app-dart/widgets_device_widget_dart.md) — 2 classes/types, 0 functions
- [`widgets/expandable_text.dart`](api/app-dart/widgets_expandable_text_dart.md) — 2 classes/types, 0 functions
- [`widgets/freemium_switch_dialog.dart`](api/app-dart/widgets_freemium_switch_dialog_dart.md) — 3 classes/types, 0 functions
- [`widgets/header_circle_button.dart`](api/app-dart/widgets_header_circle_button_dart.md) — 2 classes/types, 0 functions
- [`widgets/home_bottom_bar.dart`](api/app-dart/widgets_home_bottom_bar_dart.md) — 2 classes/types, 0 functions
- [`widgets/media_viewer_page.dart`](api/app-dart/widgets_media_viewer_page_dart.md) — 3 classes/types, 0 functions
- [`widgets/omi_confirm_dialog.dart`](api/app-dart/widgets_omi_confirm_dialog_dart.md) — 2 classes/types, 0 functions
- [`widgets/omi_map_preview.dart`](api/app-dart/widgets_omi_map_preview_dart.md) — 5 classes/types, 1 functions
- [`widgets/photos_grid.dart`](api/app-dart/widgets_photos_grid_dart.md) — 1 classes/types, 1 functions
- [`widgets/rayban_meta_input_picker_sheet.dart`](api/app-dart/widgets_rayban_meta_input_picker_sheet_dart.md) — 2 classes/types, 0 functions
- [`widgets/rayban_meta_setup_sheet.dart`](api/app-dart/widgets_rayban_meta_setup_sheet_dart.md) — 3 classes/types, 0 functions
- [`widgets/review_reading_moment.dart`](api/app-dart/widgets_review_reading_moment_dart.md) — 2 classes/types, 0 functions
- [`widgets/scanning_ripple.dart`](api/app-dart/widgets_scanning_ripple_dart.md) — 3 classes/types, 0 functions
- [`widgets/shimmer_with_timeout.dart`](api/app-dart/widgets_shimmer_with_timeout_dart.md) — 2 classes/types, 0 functions
- [`widgets/speaker_label.dart`](api/app-dart/widgets_speaker_label_dart.md) — 0 classes/types, 1 functions
- [`widgets/speaker_label_badge.dart`](api/app-dart/widgets_speaker_label_badge_dart.md) — 2 classes/types, 1 functions
- [`widgets/speaker_picker.dart`](api/app-dart/widgets_speaker_picker_dart.md) — 6 classes/types, 0 functions
- [`widgets/text_selection_controls.dart`](api/app-dart/widgets_text_selection_controls_dart.md) — 3 classes/types, 0 functions
- [`widgets/transcript.dart`](api/app-dart/widgets_transcript_dart.md) — 5 classes/types, 1 functions
- [`widgets/transcript_playback_scroll.dart`](api/app-dart/widgets_transcript_playback_scroll_dart.md) — 1 classes/types, 0 functions
- [`widgets/transcript_rows_viewport.dart`](api/app-dart/widgets_transcript_rows_viewport_dart.md) — 5 classes/types, 0 functions
- [`widgets/upgrade_alert.dart`](api/app-dart/widgets_upgrade_alert_dart.md) — 6 classes/types, 0 functions
- [`widgets/waveform_painter.dart`](api/app-dart/widgets_waveform_painter_dart.md) — 1 classes/types, 0 functions
- [`widgets/waveform_section.dart`](api/app-dart/widgets_waveform_section_dart.md) — 2 classes/types, 0 functions

### `widgets/components/`

- [`widgets/components/memory_review_card.dart`](api/app-dart/widgets_components_memory_review_card_dart.md) — 4 classes/types, 0 functions

### `widgets/extensions/`

- [`widgets/extensions/functions.dart`](api/app-dart/widgets_extensions_functions_dart.md) — 1 classes/types, 0 functions
- [`widgets/extensions/string.dart`](api/app-dart/widgets_extensions_string_dart.md) — 1 classes/types, 0 functions
