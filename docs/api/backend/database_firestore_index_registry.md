# `database.firestore_index_registry`

<small>`database/firestore_index_registry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/firestore_index_registry.py)</small>

Repository-owned Firestore query and index requirements.
The generated Firebase manifest follows query specs that own their builders and indexes.
Index-only requirements stay explicit until callers migrate to query specs.

**`INDEX_ONLY_REQUIREMENTS`** = `(FirestoreIndexRequirement('conversations_v3_pending_capture_continuation', 'conversations', 'COLLECTION', (_asc('v3_pen`

**`ACTIVE_ATTENTION_OVERRIDE_QUERY`** = `FirestoreQuerySpec(identifier='task_attention_overrides_active_by_generation', collection_group='task_attention_override`

**`CANDIDATES_COMPATIBILITY_QUERY`** = `FirestoreQuerySpec(identifier='candidates_generation_created', collection_group='candidates', query_scope='COLLECTION', `

**`LEGACY_CONVERSATION_RECOVERY_QUERY`** = `FirestoreQuerySpec(identifier='staged_tasks_legacy_conversation_recovery_by_id', collection_group='staged_tasks', query_`

**`REQUIRED_MEMORY_PROCESSING_QUERY`** = `FirestoreQuerySpec(identifier='memory_items_required_processing_by_capture', collection_group='memory_items', query_scop`

**`CANONICAL_CONSOLIDATION_QUERY`** = `FirestoreQuerySpec(identifier='memory_items_consolidation_by_capture', collection_group='memory_items', query_scope='COL`

**`STALE_PLANNER_ARCHIVE_SCAN_QUERY`** = `FirestoreQuerySpec(identifier='memory_items_stale_planner_archive_scan', collection_group='memory_items', query_scope='C`

**`STALE_PLANNER_RESTORE_REVERT_QUERY`** = `FirestoreQuerySpec(identifier='memory_items_stale_planner_restore_revert', collection_group='memory_items', query_scope=`

**`RECENT_REJECTED_MEMORY_FEEDBACK_QUERY`** = `FirestoreQuerySpec(identifier='memory_items_recent_rejected_feedback', collection_group='memory_items', query_scope='COL`

**`POLICY_EXPIRED_SHORT_TERM_QUERY`** = `FirestoreQuerySpec(identifier='memory_items_policy_expired_short_term_by_capture', collection_group='memory_items', quer`

**`EXPIRY_URGENT_SHORT_TERM_BY_CAPTURE_QUERY`** = `FirestoreQuerySpec(identifier='memory_items_expiry_urgent_short_term_by_capture', collection_group='memory_items', query`

**`CANONICAL_GRAPH_READ_QUERY`** = `FirestoreQuerySpec(identifier='memory_items_canonical_graph_read', collection_group='memory_items', query_scope='COLLECT`

**`CANONICAL_MEMORY_ATLAS_READ_QUERY`** = `FirestoreQuerySpec(identifier='memory_items_canonical_atlas_read', collection_group='memory_items', query_scope='COLLECT`

**`UNIVERSAL_CANONICAL_LIST_SCAN_QUERY`** = `FirestoreQuerySpec(identifier='memory_items_universal_list_scan', collection_group='memory_items', query_scope='COLLECTI`

**`UNIVERSAL_CANONICAL_RELEASED_PROCESSED_QUERY`** = `FirestoreQuerySpec(identifier='memory_items_released_processed_list', collection_group='memory_items', query_scope='COLL`

**`UNIVERSAL_CANONICAL_RELEASED_PENDING_QUERY`** = `FirestoreQuerySpec(identifier='memory_items_released_pending_list', collection_group='memory_items', query_scope='COLLEC`

**`_DAILY_SWEEP_ACTIVE_FACT_PREFIX`** = `(_asc('status'), _asc('kind'), _asc('subject_scope'))`

**`_DAILY_SWEEP_ACTIVE_FACT_ENTITY_PREFIX`** = `_DAILY_SWEEP_ACTIVE_FACT_PREFIX + (_asc('subject_entity_id'),)`

**`DAILY_SWEEP_ACTIVE_FACT_SUBJECT_QUERY`** = `FirestoreQuerySpec(identifier='daily_sweep_active_fact_subject', collection_group='memory_items', query_scope='COLLECTIO`

**`DAILY_SWEEP_ACTIVE_FACT_SLOT_QUERY`** = `FirestoreQuerySpec(identifier='daily_sweep_active_fact_slot', collection_group='memory_items', query_scope='COLLECTION',`

**`DAILY_SWEEP_ACTIVE_FACT_ENTITY_QUERY`** = `FirestoreQuerySpec(identifier='daily_sweep_active_fact_entity', collection_group='memory_items', query_scope='COLLECTION`

**`DAILY_SWEEP_ACTIVE_FACT_ENTITY_SLOT_QUERY`** = `FirestoreQuerySpec(identifier='daily_sweep_active_fact_entity_slot', collection_group='memory_items', query_scope='COLLE`

**`DAILY_SWEEP_ACTIVE_FACT_SUBJECT_CONTENT_QUERY`** = `FirestoreQuerySpec(identifier='daily_sweep_active_fact_subject_content', collection_group='memory_items', query_scope='C`

**`DAILY_SWEEP_ACTIVE_FACT_ENTITY_CONTENT_QUERY`** = `FirestoreQuerySpec(identifier='daily_sweep_active_fact_entity_content', collection_group='memory_items', query_scope='CO`

**`DAILY_SWEEP_ONBOARDING_COMPLETED_USERS_QUERY`** = `FirestoreQuerySpec(identifier='daily_sweep_onboarding_completed_users', collection_group='users', query_scope='COLLECTIO`

**`DAILY_SWEEP_ONBOARDING_DEVICE_COMPLETED_USERS_QUERY`** = `FirestoreQuerySpec(identifier='daily_sweep_onboarding_device_completed_users', collection_group='users', query_scope='CO`

**`DAILY_SWEEP_ONBOARDING_CONVERSATIONS_QUERY`** = `FirestoreQuerySpec(identifier='daily_sweep_onboarding_conversations', collection_group='conversations', query_scope='COL`

**`UNIVERSAL_HISTORICAL_UPDATED_LIST_SCAN_QUERY`** = `FirestoreQuerySpec(identifier='memories_universal_list_scan_updated_at', collection_group='memories', query_scope='COLLE`

**`UNIVERSAL_HISTORICAL_CREATED_LIST_SCAN_QUERY`** = `FirestoreQuerySpec(identifier='memories_universal_list_scan_created_at', collection_group='memories', query_scope='COLLE`

**`CONVERSATION_SOURCE_MEMORY_QUERY`** = `FirestoreQuerySpec(identifier='memory_items_by_conversation_source', collection_group='memory_items', query_scope='COLLE`

**`SUPERSEDED_MEMORY_BY_CANONICAL_TARGET_QUERY`** = `FirestoreQuerySpec(identifier='memory_items_superseded_by_canonical_target', collection_group='memory_items', query_scop`

**`SUPERSEDED_MEMORY_BY_LEGACY_TARGET_QUERY`** = `FirestoreQuerySpec(identifier='memory_items_superseded_by_legacy_target', collection_group='memory_items', query_scope='`

**`EXPIRED_SHORT_TERM_LIFECYCLE_QUERY`** = `FirestoreQuerySpec(identifier='memory_items_expired_short_term_by_expiry', collection_group='memory_items', query_scope=`

**`EXPIRY_URGENT_SHORT_TERM_BY_STORED_EXPIRY_QUERY`** = `FirestoreQuerySpec(identifier='memory_items_expiry_urgent_short_term_by_stored_expiry', collection_group='memory_items',`

**`DUE_MEMORY_OUTBOX_QUERY`** = `FirestoreQuerySpec(identifier='memory_outbox_due_by_availability', collection_group='memory_outbox', query_scope='COLLEC`

**`EXPIRED_MEMORY_OUTBOX_LEASE_QUERY`** = `FirestoreQuerySpec(identifier='memory_outbox_expired_lease_by_event_type', collection_group='memory_outbox', query_scope`

**`REVIEW_QUEUE_BY_FACT_QUERY`** = `FirestoreQuerySpec(identifier='memory_review_queue_by_fact', collection_group='memory_review_queue', query_scope='COLLEC`

**`REVIEW_QUEUE_BY_CONFLICT_QUERY`** = `FirestoreQuerySpec(identifier='memory_review_queue_by_conflict', collection_group='memory_review_queue', query_scope='CO`

**`REVIEW_QUEUE_BY_STATUS_QUERY`** = `FirestoreQuerySpec(identifier='memory_review_queue_by_status_impact', collection_group='memory_review_queue', query_scop`

**`REVIEW_QUEUE_ORDERED_QUERY`** = `FirestoreQuerySpec(identifier='memory_review_queue_by_impact', collection_group='memory_review_queue', query_scope='COLL`

**`REVIEW_QUEUE_BY_STATUS_ID_QUERY`** = `FirestoreQuerySpec(identifier='memory_review_queue_by_status_id', collection_group='memory_review_queue', query_scope='C`

**`DUE_IN_PROGRESS_CONTENT_QUERY`** = `FirestoreQuerySpec(identifier='conversations_in_progress_content_due', collection_group='conversations', query_scope='CO`

**`STALE_IN_PROGRESS_CONVERSATIONS_QUERY`** = `FirestoreQuerySpec(identifier='conversations_in_progress_by_finished_at', collection_group='conversations', query_scope=`

**`STALE_RECOVERY_PAGE_QUERY`** = `FirestoreQuerySpec(identifier='conversations_stale_recovery_newest_page', collection_group='conversations', query_scope=`

**`CONVERSATIONS_BY_STATUS_FINISHED_AFTER_QUERY`** = `FirestoreQuerySpec(identifier='conversations_by_status_finished_after', collection_group='conversations', query_scope='C`

**`CONVERSATIONS_ACTIVE_ORDERED_QUERY`** = `FirestoreQuerySpec(identifier='conversations_discarded_created', collection_group='conversations', query_scope='COLLECTI`

**`CONVERSATIONS_COUNT_CREATED_RANGE_QUERY`** = `FirestoreQuerySpec(identifier='conversations_count_discarded_created_range', collection_group='conversations', query_sco`

**`SYNC_RECORDING_LINEAGE_QUERY`** = `FirestoreQuerySpec(identifier='conversations_recording_lineage', collection_group='conversations', query_scope='COLLECTI`

**`SCREEN_ACTIVITY_KEYWORD_RANGE_QUERY`** = `FirestoreQuerySpec(identifier='screen_activity_keyword_timestamp_range', collection_group='screen_activity', query_scope`

**`ACTION_ITEMS_COMPLETION_ID_SCAN_QUERY`** = `FirestoreQuerySpec(identifier='action_items_completion_id_scan', collection_group='action_items', query_scope='COLLECTIO`

**`ACTION_ITEMS_CANONICAL_COMPLETION_COUNT_QUERY`** = `FirestoreQuerySpec(identifier='action_items_canonical_completion_count', collection_group='action_items', query_scope='C`

**`ACTION_ITEMS_COMPLETED_DUE_RANGE_QUERY`** = `FirestoreQuerySpec(identifier='action_items_completed_due_range', collection_group='action_items', query_scope='COLLECTI`

**`ACTION_ITEMS_CREATED_RANGE_QUERY`** = `FirestoreQuerySpec(identifier='action_items_created_range', collection_group='action_items', query_scope='COLLECTION', f`

**`MEMORIES_CREATED_RANGE_QUERY`** = `FirestoreQuerySpec(identifier='memories_created_range', collection_group='memories', query_scope='COLLECTION', filters=(`

**`CANONICAL_MEMORIES_CAPTURED_RANGE_QUERY`** = `FirestoreQuerySpec(identifier='canonical_memories_captured_range', collection_group='memory_items', query_scope='COLLECT`

**`ACTION_ITEMS_COMPLETED_CREATED_RANGE_QUERY`** = `FirestoreQuerySpec(identifier='action_items_completed_created_range', collection_group='action_items', query_scope='COLL`

**`CHAT_FIRST_DEFERRALS_DUE_QUERY`** = `FirestoreQuerySpec(identifier='chat_first_deferrals_due', collection_group='chat_first_deferrals', query_scope='COLLECTI`

**`CHAT_FIRST_DEFERRALS_SUBJECT_QUERY`** = `FirestoreQuerySpec(identifier='chat_first_deferrals_by_subject', collection_group='chat_first_deferrals', query_scope='C`

**`CHAT_FIRST_TRANSIENT_DEAD_LETTER_REPAIR_QUERY`** = `FirestoreQuerySpec(identifier='chat_first_transient_dead_letter_repair', collection_group='chat_first_dead_letters', que`

**`CURRENT_CHAT_SESSION_QUERY`** = `FirestoreQuerySpec(identifier='chat_sessions_current_by_app', collection_group='chat_sessions', query_scope='COLLECTION'`

**`CURRENT_CHAT_SESSION_ORDERED_QUERY`** = `FirestoreQuerySpec(identifier='chat_sessions_current_by_app_created_at', collection_group='chat_sessions', query_scope='`

**`MESSAGES_BY_APP_ORDERED_QUERY`** = `FirestoreQuerySpec(identifier='messages_by_app_created_at', collection_group='messages', query_scope='COLLECTION', filte`

**`NEGATIVE_FEEDBACK_EVENTS_QUERY`** = `FirestoreQuerySpec(identifier='feedback_events_negative_by_created_at', collection_group='feedback_events', query_scope=`

**`MEETING_RECEIPTS_DUE_QUERY`** = `FirestoreQuerySpec(identifier='conversation_finalization_jobs_meeting_receipts_due', collection_group='conversation_fina`

**`HOURLY_USAGE_PLAN_ATTRIBUTION_QUERY`** = `FirestoreQuerySpec(identifier='hourly_usage_plan_attribution_month', collection_group='hourly_usage', query_scope='COLLE`

**`HOURLY_USAGE_UTC_DAY_QUERY`** = `FirestoreQuerySpec(identifier='hourly_usage_utc_day', collection_group='hourly_usage', query_scope='COLLECTION', filters`

**`FINALIZATION_OLDEST_NONTERMINAL_QUERY`** = `FirestoreQuerySpec(identifier='conversation_finalization_jobs_oldest_nonterminal', collection_group='conversation_finali`

**`FINALIZATION_DEAD_LETTER_STOCK_QUERY`** = `FirestoreQuerySpec(identifier='finalization_dead_letter_stock', collection_group='conversation_finalization_jobs', query`

**`FINALIZATION_OLDEST_DEAD_LETTER_QUERY`** = `FirestoreQuerySpec(identifier='finalization_oldest_dead_letter', collection_group='conversation_finalization_jobs', quer`

**`FINALIZATION_BYOK_ABANDONED_WINDOW_QUERY`** = `FirestoreQuerySpec(identifier='finalization_byok_abandoned_window', collection_group='conversation_finalization_jobs', q`

**`FINALIZATION_BYOK_ABANDONMENT_QUERY`** = `FirestoreQuerySpec(identifier='finalization_byok_active_candidates', collection_group='conversation_finalization_jobs', `

**`FINALIZATION_BYOK_RECLAIM_QUERY`** = `FirestoreQuerySpec(identifier='finalization_byok_reclaim_candidates', collection_group='conversation_finalization_jobs',`

**`FINALIZATION_STALE_IN_PROGRESS_QUERY`** = `FirestoreQuerySpec(identifier='finalization_stale_in_progress_candidates', collection_group='conversations', query_scope`

**`CONVERSATION_KEYFRAME_JOBS_DEVICE_STATE_QUERY`** = `FirestoreQuerySpec(identifier='conversation_keyframe_jobs_device_state', collection_group='conversation_keyframe_jobs', `

**`SCREEN_ACTIVITY_KEYFRAME_QUERY`** = `FirestoreQuerySpec(identifier='screen_activity_keyframe_device_generation_timestamp', collection_group='screen_activity'`

**`FRAME_VISION_OUTPUT_EXPIRY_QUERY`** = `FirestoreQuerySpec(identifier='frame_vision_receipts_output_expiry', collection_group='frame_vision_receipts', query_sco`

**`FRAME_REQUEST_METADATA_EXPIRY_QUERY`** = `FirestoreQuerySpec(identifier='frame_requests_terminal_metadata_expiry', collection_group='frame_requests', query_scope=`

**`MESSAGES_BY_SESSION_ORDERED_QUERY`** = `FirestoreQuerySpec(identifier='messages_by_session_created_at', collection_group='messages', query_scope='COLLECTION', f`

**`DAY3_REENGAGEMENT_SIGNUP_COHORT_QUERY`** = `FirestoreQuerySpec(identifier='users_signup_platform_signup_os_signup_at_range', collection_group='users', query_scope='`

**`DAY3_REENGAGEMENT_DAY_ZERO_CONVERSATIONS_QUERY`** = `FirestoreQuerySpec(identifier='conversations_created_range_day_zero', collection_group='conversations', query_scope='COL`

**`DAY3_REENGAGEMENT_RETURNED_CONVERSATIONS_QUERY`** = `FirestoreQuerySpec(identifier='conversations_created_after_day_zero', collection_group='conversations', query_scope='COL`

**`DAILY_SUMMARY_RECIPIENTS_QUERY`** = `FirestoreQuerySpec(identifier='daily_summary_recipients_by_hour_and_zone', collection_group='users', query_scope='COLLEC`

**`CONVERSATIONS_SMART_MERGE_PRECEDING_QUERY`** = `FirestoreQuerySpec(identifier='conversations_smart_merge_preceding', collection_group='conversations', query_scope='COLL`

**`CONVERSATIONS_SMART_MERGE_PARTITION_QUERY`** = `FirestoreQuerySpec(identifier='conversations_smart_merge_device_preceding', collection_group='conversations', query_scop`

**`CONVERSATION_PHOTOS_NAME_RANGE_QUERY`** = `FirestoreQuerySpec(identifier='conversation_photos_name_range_export', collection_group='photos', query_scope='COLLECTIO`

**`QUERY_SPECS`** = `(*HOME_FEED_QUERY_SPECS, MCP_DAILY_RECORDINGS_QUERY, *MCP_MEMORY_FILTER_QUERIES.values(), *REVIEW_QUERY_SPECS, ACTION_IT`

**`_INDEX_ONLY_REQUIREMENT_SIGNATURES`** = `frozenset((requirement.signature for requirement in INDEX_ONLY_REQUIREMENTS))`

**`INDEX_REQUIREMENTS`** = `(*INDEX_ONLY_REQUIREMENTS, *_query_spec_index_requirements())`

**`_FIELD_MODES`** = `{'ASCENDING', 'DESCENDING', 'CONTAINS'}`


## Functions

### `firebase_index_manifest() -> dict[str, list[dict[str, Any]]]`

Return Firebase's canonical composite-index manifest deterministically.

## Internal functions

### `_asc(field_path: str) -> FirestoreIndexField`

### `_desc(field_path: str) -> FirestoreIndexField`

### `_contains(field_path: str) -> FirestoreIndexField`

### `_index_fields_need_composite_manifest(index_fields: tuple[FirestoreIndexField, ...]) -> bool`

Return True when Firestore will not serve this order from automatic indexes.

Automatic single-field indexes cover ``field ASC, __name__ ASC`` and
``field DESC, __name__ DESC`` only. A lone ordered field with an opposite
``__name__`` direction is a composite Firestore must be given explicitly
(#11684). Multi-field orders always need the composite manifest.
Array-contains (+ ``__name__``) stays out of the composite manifest — the
existing unified-memory index contract keeps those automatic.

### `_query_spec_index_requirements() -> tuple[FirestoreIndexRequirement, ...]`

One composite index per signature, even when two serving queries share it.
