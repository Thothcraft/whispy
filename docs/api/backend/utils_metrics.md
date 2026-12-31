# `utils.metrics`

<small>`utils/metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/metrics.py)</small>

**`OMI_MCP_OAUTH_TOKEN_TOTAL`** = `Counter('omi_mcp_oauth_token_total', 'MCP OAuth token requests by bounded grant type and terminal outcome', ['grant_type`

**`SCREEN_TASK_GATE_FRAMES_TOTAL`** = `Counter('omi_screen_task_gate_frames_total', 'Screen-task gate HTTP admissions by bounded terminal outcome', ['outcome']`

**`SCREEN_TASK_CLIENT_BYPASS_TOTAL`** = `Counter('omi_screen_task_client_bypass_total', 'Flagged screenshot requests that bypassed a usable client gate', [])`

**`OMI_LISTEN_STT_UNAVAILABLE_TOTAL`** = `Counter('omi_listen_stt_unavailable_total', 'Listen sessions rejected before STT setup because providers or reconnect bu`

**`OMI_PRODUCT_EVENT_TOTAL`** = `Counter('omi_product_event_total', 'Product events by bounded event, client kind, and app build. Counters are per-pod; a`

**`OMI_PRODUCT_EVENT_USER_DAILY_OVER_TOTAL`** = `Counter('omi_product_event_user_daily_over_total', 'Pod-local uid-days whose product-event tally crossed a closed thresh`

**`BACKEND_LISTEN_ACTIVE_WS_CONNECTIONS`** = `Gauge('backend_listen_active_ws_connections', 'Number of currently active WebSocket connections in backend-listen')`

**`PUSHER_ACTIVE_WS_CONNECTIONS`** = `Gauge('pusher_active_ws_connections', 'Number of currently active WebSocket connections in pusher')`

**`PUSHER_STORAGE_PCM_INFLIGHT_BYTES`** = `Gauge('omi_pusher_storage_pcm_inflight_bytes', 'PCM payload bytes in custody storage awaits; enabled byte admission reta`

**`PUSHER_STORAGE_PCM_BUDGET_LIMIT_BYTES`** = `Gauge('omi_pusher_storage_pcm_budget_limit_bytes', 'Pusher storage PCM byte budget limit; zero means no budget is enforc`

**`PUSHER_STORAGE_PCM_REFUSALS_TOTAL`** = `Counter('omi_pusher_storage_pcm_refusals_total', 'Custody PCM submissions refused before storage; no receipt or ACK', ['`

**`PUSHER_STORAGE_PCM_ERRORS_TOTAL`** = `Counter('omi_pusher_storage_pcm_errors_total', 'PCM admission accounting faults and late post-cancellation storage failu`

**`PUSHER_QUEUE_DROPS`** = `Counter('pusher_queue_drops_total', 'Pusher queue items dropped by bounded queue name', ['queue'])`

**`PUSHER_QUEUE_DROPPED_BYTES`** = `Counter('pusher_queue_dropped_bytes_total', 'Pusher queue bytes dropped by bounded queue name', ['queue'])`

**`PUSHER_PRIVATE_CLOUD_UPLOAD_DROPS`** = `Counter('pusher_private_cloud_upload_drops_total', 'Private cloud audio batches dropped after exhausting upload attempts`

**`PUSHER_CIRCUIT_BREAKER_STATE`** = `Gauge('pusher_circuit_breaker_state', 'Pusher circuit breaker state (0=closed, 1=open, 2=half_open)')`

**`PUSHER_CIRCUIT_BREAKER_REJECTIONS`** = `Counter('pusher_circuit_breaker_rejections_total', 'Total pusher connection attempts rejected by circuit breaker')`

**`PUSHER_SESSION_DEGRADED`** = `Gauge('pusher_sessions_degraded', 'Number of sessions currently in degraded mode (pusher unavailable)')`

**`OMI_JOURNEY_ACCEPTED_TOTAL`** = `Counter('omi_journey_accepted_total', 'Accepted real-traffic product journeys by closed journey name', ['journey'])`

**`OMI_JOURNEY_TERMINAL_TOTAL`** = `Counter('omi_journey_terminal_total', 'Terminal real-traffic product journey outcomes by closed journey and outcome name`

**`JOURNEY_LATENCY_BUCKETS`** = `(0.5, 1, 2.5, 5, 10, 30, 60, 300, 3600, 21600)`

**`OMI_JOURNEY_LATENCY_SECONDS`** = `Histogram('omi_journey_latency_seconds', 'Elapsed time from accepted real-traffic journey to terminal outcome', ['journe`

**`OMI_CAPTURE_FINALIZATION_RECONCILIATIONS_TOTAL`** = `Counter('omi_capture_finalization_reconciliations_total', 'Reconciliation attempts for stale nonterminal capture finaliz`

**`OMI_CAPTURE_EVIDENCE_ENVELOPES_TOTAL`** = `Counter('omi_capture_evidence_envelopes_total', 'S1 metadata attempts on existing writes, by fixed ingest path and cover`

**`OMI_AUDIO_TIMELINE_SEGMENTS_TOTAL`** = `Counter('omi_audio_timeline_segments_total', 'Live transcript segments by audio-timeline mapping outcome', ['mode', 'out`

**`OMI_LIVE_AUDIO_CAPTURE_WINDOWS_TOTAL`** = `Counter('omi_live_audio_capture_windows_total', 'Committed legacy live segment versions by capture-window availability',`

**`OMI_LIVE_AUDIO_CAPTURE_ATTRIBUTION_TOTAL`** = `Counter('omi_live_audio_capture_attribution_total', 'Committed legacy live capture windows by cause and population (vers`

**`AUDIO_TIMELINE_REJECT_REASONS`** = `('non_numeric', 'non_finite', 'zero_length', 'outside_accepted_sends', 'collapsed_interval', 'discontinuous_interval', '`

**`OMI_AUDIO_TIMELINE_REJECTS_TOTAL`** = `Counter('omi_audio_timeline_rejects_total', 'Provider epoch translation rejects by bounded reason', ['mode', 'reason', '`

**`OMI_AUDIO_TIMELINE_MAPPED_TOTAL`** = `Counter('omi_audio_timeline_mapped_total', 'Mapped provider intervals by bounded adapter', ['mode', 'provider', 'send_pa`

**`OMI_AUDIO_TIMELINE_ELAPSED_VALIDATION_TOTAL`** = `Counter('omi_audio_timeline_elapsed_validation_total', 'Mapped capture windows compared with raw VAD speech decisions', `

**`AUDIO_TIMELINE_SEND_PATHS`** = `('vad_gate_active', 'vad_gate_passthrough', 'direct_unrecorded', 'direct_recorded', 'managed_chain', 'replay_failover', `

**`AUDIO_TIMELINE_VAD_STATES`** = `('active', 'passthrough', 'off', 'failed', 'unknown')`

**`OMI_AUDIO_TIMELINE_PROVIDER_SOCKETS_TOTAL`** = `Counter('omi_audio_timeline_provider_sockets_total', 'Selected provider sockets by bounded send path and VAD state', ['p`

**`OMI_AUDIO_TIMELINE_PAST_SEND_TOTAL`** = `Counter('omi_audio_timeline_past_send_total', 'Provider segments past the last accepted send by seconds', ['provider', '`

**`AUDIO_TIMELINE_OUTSIDE_SUBREASONS`** = `('empty_map', 'before_first_send', 'after_last_send', 'interior_hole', 'evicted')`

**`OMI_AUDIO_TIMELINE_OUTSIDE_SENDS_TOTAL`** = `Counter('omi_audio_timeline_outside_sends_total', 'Outside accepted-send refusals by bounded map geometry (not inferred `

**`OMI_AUDIO_TIMELINE_CALLBACK_ERRORS_TOTAL`** = `Counter('omi_audio_timeline_callback_errors_total', 'Deferred provider callback failures by bounded adapter', ['mode', '`

**`AUDIO_TIMELINE_PROVIDERS`** = `('modulate', 'soniox', 'deepgram', 'parakeet', 'unknown')`

**`OMI_AUDIO_TIMELINE_COVERAGE_TOTAL`** = `Counter('omi_audio_timeline_coverage_total', 'Audio-linked coverage checks observed at bounded reconciliation points', [`

**`OMI_AUDIO_TIMELINE_REPLAY_CONFLICTS_TOTAL`** = `Counter('omi_audio_timeline_replay_conflicts_total', 'v2 audio frames dropped because an already-accepted range holds di`

**`OMI_AUDIO_TIMELINE_CHUNKS_WRITTEN_TOTAL`** = `Counter('omi_audio_timeline_chunks_written_total', 'Successful audio chunk upload completions, by span metadata presence`

**`PUSHER_SILENT_RUN_FLUSHES_SKIPPED_TOTAL`** = `Counter('pusher_silent_run_flushes_skipped_total', 'All-zero private-cloud runs not enqueued; their bytes are reproduced`

**`PUSHER_RECONCILE_LISTS_SKIPPED_TOTAL`** = `Counter('pusher_reconcile_lists_skipped_total', 'Private-cloud span uploads that skipped the per-flush replay-reconcile `

**`OMI_LISTEN_PUSHER_AUDIO_DISCARDED_BYTES_TOTAL`** = `Counter('omi_listen_pusher_audio_discarded_bytes_total', 'Listen-side pusher audio envelope bytes discarded without rese`

**`OMI_AUDIO_PLACEMENT_TOTAL`** = `Counter('omi_audio_placement_total', 'Audio placement outcomes for embeddable segments, by reason', ['reason'])`

**`OMI_LIVE_SPEAKER_COLLAPSE_TOTAL`** = `Counter('omi_live_speaker_collapse_total', 'Single-voice live segment runs with repeated rejected voice matches (observa`

**`OMI_SPEAKER_ID_MATCH_EXITS_TOTAL`** = `Counter('omi_speaker_id_match_exits_total', 'Live speaker-ID detections that returned before a match decision, by bounde`

**`OMI_SPEAKER_CLIP_COVERAGE_TOTAL`** = `Counter('omi_speaker_clip_coverage_total', 'Legacy speaker clip extraction by bounded coverage, reason and caller', ['ou`

**`OMI_PERSON_VOICE_LEARNING_TOTAL`** = `Counter('omi_person_voice_learning_total', 'Person voice-learning attempts by bounded outcome', ['outcome'])`

**`OMI_CONVERSATION_SUMMARY_VECTOR_UPSERTS_TOTAL`** = `Counter('omi_conversation_summary_vector_upserts_total', 'Conversation summary vector writes by bounded outcome', ['outc`

**`OMI_CHAT_SEARCH_TOOL_OUTCOMES_TOTAL`** = `Counter('omi_chat_search_tool_outcomes_total', 'Chat conversation retrieval paths by bounded outcome', ['path', 'outcome`

**`LAZY_DESKTOP_DEFERRAL_EVENTS`** = `frozenset({'stored', 'fenced', 'enrich_started', 'enrich_lost_ownership', 'enrich_reacquire_error', 'enrich_complete', '`

**`LAZY_DESKTOP_DEFERRAL_TOTAL`** = `Counter('lazy_desktop_deferral_total', 'Lazy desktop deferral lifecycle: store at capture and first-open enrichment outc`

**`CONVERSATION_RELEVANCE_LABELS`** = `{'trigger': DECISION_TRIGGERS, 'verdict': frozenset({'keep', 'discard'}), 'decided_by': frozenset({'policy', 'user', 'ru`

**`CONVERSATION_RELEVANCE_DECISION_TOTAL`** = `Counter('omi_conversation_relevance_decision_total', 'Conversation relevance decisions by processing trigger, verdict, d`

**`_RELEVANCE_REASON`** = `re.compile('^[a-z][a-z0-9_]{0,39}$')`

**`JEV_DECISION_LABELS`** = `{'lane': frozenset({'conversation_relevance', 'screen_task', 'capture_same_scene', 'capture_resummary', 'conversation_sm`

**`JEV_DECISION_TOTAL`** = `Counter('omi_jev_decision_total', 'Jev decision-model questions by product lane and outcome. Never labeled by uid. Per-p`

**`JEV_DECISION_LATENCY_SECONDS`** = `Histogram('omi_jev_decision_latency_seconds', 'Wall time of one Jev question including its single retry, by product lane`

**`CONVERSATION_RELEVANCE_SCORER_TOTAL`** = `Counter('omi_conversation_relevance_scorer_total', 'Paid relevance scorer outcomes; failures enter the cheaper decision `

**`CONVERSATION_RELEVANCE_CIRCUIT_TOTAL`** = `Counter('omi_conversation_relevance_circuit_total', 'Primary relevance circuit transitions; open skips all paid decision`

**`OMI_CLIENT_JOURNEY_ACCEPTED_TOTAL`** = `Counter('omi_client_journey_accepted_total', 'Accepted client-segmented product journeys by bounded journey and client k`

**`OMI_CLIENT_JOURNEY_TERMINAL_TOTAL`** = `Counter('omi_client_journey_terminal_total', 'Terminal client-segmented product journey outcomes; reason is a closed iss`

**`OMI_CLIENT_JOURNEY_ISSUES_TOTAL`** = `Counter('omi_client_journey_issues_total', 'Bounded issue detail for failed or degraded client-segmented product journey`

**`OMI_CLIENT_JOURNEY_DURATION_SECONDS`** = `Histogram('omi_client_journey_duration_seconds', 'Elapsed time from acceptance to terminal client-segmented journey outc`

**`LISTEN_FINALIZATION_OLDEST_NONTERMINAL_AGE_SECONDS`** = `Gauge('listen_finalization_oldest_nonterminal_age_seconds', 'Global age of the oldest queued or leased listen finalizati`

**`LISTEN_FINALIZATION_OLDEST_BLOCKED_BYOK_AGE_SECONDS`** = `Gauge('listen_finalization_oldest_blocked_byok_age_seconds', 'Legacy global age since created_at; recent state-entry dwe`

**`LISTEN_FINALIZATION_OLDEST_DEAD_LETTER_AGE_SECONDS`** = `Gauge('listen_finalization_oldest_dead_letter_age_seconds', 'Global time in dead_letter for the oldest terminal_at times`

**`LISTEN_FINALIZATION_BYOK_SESSION_ABANDONED_LAST_24H`** = `Gauge('listen_finalization_byok_session_abandoned_last_24h', 'Global COUNT of dead_letter jobs with byok_session_abandon`

**`LISTEN_FINALIZATION_SUMMARY_LAST_SUCCESS_TIMESTAMP_SECONDS`** = `Gauge('listen_finalization_summary_last_success_timestamp_seconds', 'Unix timestamp of the last successful Firestore fin`

**`_LISTEN_FINALIZATION_SUMMARY_METRIC_LOCK`** = `threading.Lock()`

**`OMI_QUEUE_OLDEST_READY_AGE_SECONDS`** = `Gauge('omi_queue_oldest_ready_age_seconds', 'Age in seconds of the oldest ready durable-queue item; replicated per proce`

**`OMI_QUEUE_NAMES`** = `('memory_outbox', 'candidate_integration_outbox', 'conversation_finalization_jobs', 'daily_summary_hour_groups', 'vector`

**`OMI_QUEUE_OLDEST_READY_SAMPLE_UNKNOWN`** = `Gauge('omi_queue_oldest_ready_sample_unknown', 'Whether the latest durable-queue age sample is unknown; aggregate with m`

**`CANDIDATE_INTEGRATION_SWEEP_DISPOSITIONS`** = `('dead_letter_generation_mismatch', 'dead_letter_in_doubt', 'dead_letter_malformed', 'dead_letter_missing_created_at', '`

**`OMI_CANDIDATE_INTEGRATION_SWEEP_TOTAL`** = `Counter('omi_candidate_integration_sweep_total', 'Candidate integration outbox sweep rows by closed disposition', ['disp`

**`OMI_ERROR_CLASS_SWEEP_TOTAL`** = `Counter('omi_error_class_sweep_total', 'Error-class sentinel sweep ticks by outcome', ['outcome'])`

**`OMI_ERROR_CLASS_ALERT_FIRING`** = `Gauge('omi_error_class_alert_firing', 'Error classes currently firing a new/surge alert (1) on the last sweep tick', ['f`

**`OMI_ERROR_CLASS_ALERT_FIRED_TOTAL`** = `Counter('omi_error_class_alert_fired_total', 'Error-class new/surge alert firings by class', ['fingerprint', 'service'])`

**`OMI_ERROR_CLASS_LAST_FIRED_TIMESTAMP`** = `Gauge('omi_error_class_last_fired_timestamp_seconds', 'Unix time of the most recent new/surge firing per error class', [`

**`OMI_APP_REVIEW_CONFIG_ALERT_TOTAL`** = `Counter('omi_app_review_config_alert_total', 'App-review hide lifecycle alerts by platform and bounded reason', ['platfo`

**`OMI_APP_REVIEW_CONFIG_LAST_ALERT_TIMESTAMP`** = `Gauge('omi_app_review_config_last_alert_timestamp_seconds', 'Unix time of the latest app-review hide lifecycle alert by `

**`OMI_APP_REVIEW_CONFIG_SWEEP_TOTAL`** = `Counter('omi_app_review_config_sweep_total', 'App-review lifecycle sweep ticks by overall outcome', ['outcome'])`

**`OMI_APP_REVIEW_CONFIG_LAST_SWEEP_TIMESTAMP`** = `Gauge('omi_app_review_config_last_sweep_timestamp_seconds', 'Unix time of the most recent completed app-review lifecycle`

**`LISTEN_FINALIZATION_JOB_STATUS`** = `Gauge('listen_finalization_jobs', 'Global durable listen finalization job count by non-success status; replicated per pr`

**`LISTEN_FINALIZATION_DURABLE_JOBS`** = `Gauge('listen_finalization_durable_jobs', 'Global authoritative Firestore finalization jobs by closed durable lifecycle `

**`MEETING_NOTES_EVIDENCE_WAIT_TOTAL`** = `Counter('meeting_notes_evidence_wait_total', 'Desktop meeting finalizations by screen-evidence admission outcome', ['out`

**`CONVERSATION_ORPHANED_UNFINALIZED`** = `Counter('omi_conversation_orphaned_unfinalized', 'Quiet content-bearing conversations observed without a finalization jo`

**`LISTEN_FINALIZATION_RETRIES_TOTAL`** = `Counter('listen_finalization_retries_total', 'Durable listen finalization jobs replayed by the reconciler')`

**`LISTEN_FINALIZATION_DEAD_LETTER_TOTAL`** = `Counter('listen_finalization_dead_letter_total', 'Listen finalization jobs terminalized after their final Cloud Tasks at`

**`FINALIZATION_DEAD_LETTER_CAUSES`** = `('donor_receipt_revision_changed', 'refresh_lease_busy', 'survivor_changed_before_refresh', 'refresh_not_persisted', 'su`

**`OMI_CONVERSATION_FINALIZATION_DEAD_LETTER_TOTAL`** = `Counter('omi_conversation_finalization_dead_letter_total', 'Terminal listen finalization jobs by bounded cause class', [`

**`OMI_CONVERSATION_FINALIZATION_BUDGET_REQUEUES_TOTAL`** = `Counter('omi_conversation_finalization_budget_requeues_total', 'Attempt-budget exhaustion delayed requeues granted, by b`

**`LISTEN_FINALIZATION_STALE_PROCESSING_RECONCILIATIONS_TOTAL`** = `Counter('listen_finalization_stale_processing_reconciliations_total', 'Stale bare-processing conversation reconciliation`

**`LISTEN_FINALIZATION_BYOK_SESSION_ABANDONED_TOTAL`** = `Counter('listen_finalization_byok_session_abandoned_total', 'Best-effort post-commit BYOK abandonment signal; use the do`

**`LISTEN_FINALIZATION_BYOK_ABANDONMENTS_TOTAL`** = `Counter('listen_finalization_byok_abandonments_total', 'Stranded BYOK finalization job dispositions by the abandonment s`

**`LLM_GATEWAY_CHAT_EXTRACTION_REQUESTS`** = `Counter('llm_gateway_chat_extraction_requests_total', 'LLM gateway routing outcomes by feature (serving, fallback, direc`

**`LLM_GATEWAY_DIRECT_EXCEPTION_REQUESTS`** = `Counter('llm_gateway_direct_exception_requests_total', 'Inventoried direct-provider surfaces used while gateway feature `

**`LLM_GATEWAY_CIRCUIT_OPEN`** = `Gauge('llm_gateway_circuit_open', 'Whether this backend process is bypassing the LLM gateway after transport failures')`

**`LLM_GATEWAY_CLIENT_FIRST_BYTE_SECONDS`** = `Histogram('llm_gateway_client_first_byte_seconds', 'Client time until the gateway returns a non-streaming response, firs`

**`DESKTOP_UPDATE_RESOLUTION_TOTAL`** = `Counter('desktop_update_resolution_total', 'Desktop update channel resolutions by platform, channel, source, and app bui`

**`DESKTOP_UPDATE_POINTER_MISMATCH_TOTAL`** = `Counter('desktop_update_pointer_mismatch_total', 'Desktop update pointer and legacy release mismatches', ['platform', 'c`

**`DESKTOP_UPDATE_POINTER_AGE_SECONDS`** = `Gauge('desktop_update_pointer_age_seconds', 'Age of the selected desktop update pointer', ['platform', 'channel'])`

**`DESKTOP_UPDATE_LKG_AGE_SECONDS`** = `Gauge('desktop_update_lkg_age_seconds', 'Age of the selected desktop update last-known-good cache entry', ['platform', '`

**`DESKTOP_UPDATE_FEED_VALID`** = `Gauge('desktop_update_feed_valid', 'Whether a valid desktop update was resolved for a channel', ['platform', 'channel'])`

**`OMI_SYNC_DISPATCH_ATTEMPTS_TOTAL`** = `Counter('omi_sync_dispatch_attempts_total', 'Sync v2 dispatch attempts by selected mode and app build (denominator for f`

**`OMI_SYNC_DISPATCH_FAILURES_TOTAL`** = `Counter('omi_sync_dispatch_failures_total', 'Sync v2 Cloud Tasks staging failures by closed reason', ['reason'])`

**`OMI_SYNC_LANE_JOBS_TOTAL`** = `Counter('omi_sync_lane_jobs_total', 'Sync jobs admitted by lane, capture-time trust, and outcome', ['lane', 'trust', 'ou`

**`OMI_SYNC_LANE_SPEECH_MS_TOTAL`** = `Counter('omi_sync_lane_speech_ms_total', 'Successfully reserved sync speech milliseconds by lane', ['lane'])`

**`OMI_SYNC_LANE_ADMISSIONS_TOTAL`** = `Counter('omi_sync_lane_admissions_total', 'V2 sync upload lane decisions after the legacy fresh budget', ['lane', 'trust`

**`OMI_SYNC_CAPTURE_TIME_TOTAL`** = `Counter('omi_sync_capture_time_total', 'Sync upload capture-time admission outcomes under the shared future-skew toleran`

**`OMI_PIPELINE_RECORD_WAIT_ANSWERS_TOTAL`** = `Counter('omi_pipeline_record_wait_answers_total', 'Registered-record upload waits answered by bounded reason', ['reason'`

**`OMI_PIPELINE_RECORD_WAIT_MEMO_HITS_TOTAL`** = `Counter('omi_pipeline_record_wait_memo_hits_total', 'Registered-record upload wait memo hits by bounded memo kind', ['me`

**`OMI_SYNC_RECORDING_AGE_SECONDS`** = `Histogram('omi_sync_recording_age_seconds', 'Oldest recording age at sync admission by lane', ['lane'], buckets=(300, 18`

**`OMI_SYNC_QUEUE_WAIT_SECONDS`** = `Histogram('omi_sync_queue_wait_seconds', 'Cloud Tasks queue wait before sync processing by lane', ['lane'], buckets=(1, `

**`OMI_SYNC_BACKFILL_DAILY_USED_MS`** = `Gauge('omi_sync_backfill_daily_used_ms', 'Current UTC-day processed speech milliseconds reserved by historical sync')`

**`OMI_TRANSCRIPTION_ACCEPTED_TOTAL`** = `Counter('omi_voice_transcription_accepted_total', 'Accepted prerecorded transcription journeys by bounded route and runt`

**`OMI_TRANSCRIPTION_COMPLETED_TOTAL`** = `Counter('omi_voice_transcription_completed_total', 'Terminal semantic outcomes for accepted prerecorded transcription jo`

**`OMI_TRANSCRIPTION_LATENCY_SECONDS`** = `Histogram('omi_voice_transcription_latency_seconds', 'End-to-end latency for accepted prerecorded transcription journeys`

**`OMI_TRANSCRIPTION_AUDIO_SECONDS_TOTAL`** = `Counter('omi_voice_transcription_audio_seconds_total', 'Audio seconds submitted for accepted prerecorded transcription j`

**`OMI_SYNC_TRANSCRIPTION_SEGMENTS_TOTAL`** = `Counter('omi_sync_transcription_segments_total', 'Terminal semantic outcomes for sync transcription segments', ['provide`

**`OMI_SYNC_TRANSCRIPTION_JOBS_TOTAL`** = `Counter('omi_sync_transcription_job_total', 'Terminal semantic outcomes for sync transcription jobs', ['provider', 'mode`

**`OMI_SYNC_EMPTY_SUCCESS_GUARD_TOTAL`** = `Counter('omi_sync_empty_success_guard_total', 'Zero-word sync segment dispositions at the silence decision, by provider `

**`OMI_SYNC_BRIDGE_RETRACTION_TOTAL`** = `Counter('omi_sync_bridge_retraction_total', 'Sync-bridge donor retraction outcomes. Labels are a closed set: outcome=att`

**`OMI_SYNC_BRIDGE_CONTAINED_DONOR_SHADOW_TOTAL`** = `Counter('omi_sync_bridge_contained_donor_shadow_total', 'Shadow-mode outcomes for a processed sync donor the contained-d`

**`OMI_SYNC_INTERNAL_FAILURES_TOTAL`** = `Counter('omi_sync_internal_failures_total', 'Sync job/segment failures in persistence or finalize, by bounded internal c`

**`OMI_SYNC_BRIDGE_AUDIO_COPY_TOTAL`** = `Counter('omi_sync_bridge_audio_copy_total', 'Per-object sync-bridge audio copies. outcome=copied|skipped (destination al`

**`OMI_SYNC_FRESH_CONVERSATION_TURN_TOTAL`** = `Counter('omi_sync_fresh_conversation_turn_total', 'Fresh-lane per-conversation persistence turns. outcome=acquired|waite`

**`OMI_LIVE_STT_TERMINAL_FAILURES_TOTAL`** = `Counter('omi_live_stt_terminal_failures_total', 'Terminal live-STT failures by bounded provider, outcome, client platfor`

**`OMI_LIVE_STT_ACCEPTED_TOTAL`** = `Counter('omi_live_stt_accepted_total', 'Accepted live-STT attempts by bounded provider, client platform, and deployment `

**`OMI_LIVE_STT_AUDIO_SECONDS_TOTAL`** = `Counter('omi_live_stt_audio_seconds_total', 'VAD speech seconds flushed for backend-provider live-STT sessions (speech s`

**`OMI_LIVE_STT_MISALIGNED_FRAMES_TOTAL`** = `Counter('omi_live_stt_misaligned_frames_total', 'Live-STT frames that were not a whole number of 16-bit samples, by prov`

**`OMI_STT_STREAM_CLOSE_TOTAL`** = `Counter('omi_stt_stream_close_total', 'Live-STT provider stream-close frames by bounded provider and bounded reason', ['`

**`OMI_VAD_GATE_AUDIO_SECONDS_TOTAL`** = `Counter('omi_vad_gate_audio_seconds_total', 'Live VAD gate audio seconds by gate outcome and mode', ['outcome', 'mode'])`

**`OMI_VAD_GATE_SESSIONS_TOTAL`** = `Counter('omi_vad_gate_sessions_total', 'Live VAD gate sessions by mode', ['mode'])`

**`OMI_LISTEN_EDGE_SHADOW_SESSIONS_TOTAL`** = `Counter('omi_listen_edge_shadow_sessions_total', 'Listen sessions mirrored to listen-edge by how the mirror ended', ['ou`

**`OMI_LIVE_STT_TERMINAL_TOTAL`** = `Counter('omi_live_stt_terminal_total', 'Terminal live-STT outcomes for accepted attempts by bounded labels', ['provider'`

**`OMI_LIVE_SESSION_TRANSCRIPT_OUTCOME_TOTAL`** = `Counter('omi_live_session_transcript_outcome_total', 'Terminal transcript outcome per backend-STT live listen session (t`

**`OMI_STT_PROVIDER_CIRCUIT_OPEN`** = `Gauge('omi_stt_provider_circuit_open', 'Whether the process-local STT provider breaker is currently refusing traffic (1)`

**`OMI_STT_PROVIDER_CIRCUIT_TRIP_TOTAL`** = `Counter('omi_stt_provider_circuit_trip_total', 'STT provider breaker transitions into open by bounded cause (serve-death`

**`OMI_STT_PROVIDER_CONNECT_TOTAL`** = `Counter('omi_stt_provider_connect_total', 'Live-STT provider connection attempts by bounded provider, outcome, and error`

**`OMI_LIVE_STT_OPEN_STREAMS`** = `Gauge('omi_live_stt_open_streams', 'Currently open provider sockets serving live STT, by bounded provider', ['provider']`

**`OMI_STT_PROVIDER_RETIRED`** = `Gauge('omi_stt_provider_retired', 'STT providers this deployment has retired (unfunded or decommissioned legs alerts mus`

**`OMI_LISTEN_ACCEPTED_TOTAL`** = `Counter('omi_listen_accepted_total', 'STT-admitted /v4/listen sessions by bounded transcription source, client platform,`

**`OMI_LISTEN_LIVE_NO_AUDIO_SESSIONS`** = `Gauge('omi_listen_live_no_audio_sessions', 'Open backend-STT sockets awaiting first decoded frame for 300s, or receiving`

**`OMI_LISTEN_REALTIME_DEMAND_SECONDS_TOTAL`** = `Counter('omi_listen_realtime_demand_seconds_total', 'Live listen session wall seconds by real-time demand bucket, bounde`

**`OMI_CLOUD_LIVE_STT_MODE_SESSIONS_TOTAL`** = `Counter('omi_cloud_live_stt_mode_sessions_total', 'Listen sessions by resolved CLOUD_LIVE_STT_MODE and whether the clien`

**`OMI_CLOUD_LIVE_STT_SAVED_SECONDS_TOTAL`** = `Counter('omi_cloud_live_stt_saved_seconds_total', 'Decoded listen audio seconds that would have been sent to a cloud str`

**`OMI_LISTEN_SERVER_BATCH_SUPPRESSION_TOTAL`** = `Counter('omi_listen_server_batch_suppression_total', 'Server batch suppression decisions at STT initialization (includin`

**`OMI_LISTEN_LOCAL_PREVIEW_SESSIONS_TOTAL`** = `Counter('omi_listen_local_preview_sessions_total', 'Listen sessions by mobile local-preview lane admission outcome (clos`

**`OMI_LISTEN_DEFERRED_STREAM_OPENED_TOTAL`** = `Counter('omi_listen_deferred_stream_opened_total', 'Deferred cloud live STT streams opened because audio reached the soc`

**`OMI_LISTEN_AUDIO_OUTCOME_TOTAL`** = `Counter('omi_listen_audio_outcome_total', 'Per-session listen audio outcomes by bounded transcription source, outcome, a`

**`OMI_LISTEN_AUDIO_DECODE_FAILURES_TOTAL`** = `Counter('omi_listen_audio_decode_failures_total', 'Undecodable /v4/listen audio frames by bounded declared codec and cli`

**`OMI_LISTEN_UNKNOWN_CHANNEL_PREFIX_TOTAL`** = `Counter('omi_listen_unknown_channel_prefix_total', 'Multi-channel frames dropped for an unknown channel prefix, by bound`

**`OMI_LISTEN_ZERO_BYTE_SESSION_TOTAL`** = `Counter('omi_listen_zero_byte_session_total', 'VAD-gated /v4/listen sessions that tore down after receiving literally no`

**`OMI_LISTEN_NO_AUDIO_TEARDOWN_TOTAL`** = `Counter('omi_listen_no_audio_teardown_total', 'Accepted /v4/listen sessions that tore down before any first audio byte, `

**`OMI_SYNC_INTAKE_TOTAL`** = `Counter('omi_sync_intake_total', 'Sync conversation intake outcomes (created vs merged) by bounded outcome and projected`

**`OMI_SYNC_LINEAGE_RESOLVE_TOTAL`** = `Counter('omi_sync_lineage_resolve_total', 'Sync lineage binding decisions. outcome is a closed set: bound|split_across_g`

**`OMI_ACTION_ITEM_IDENTITY_TOTAL`** = `Counter('omi_action_item_identity_total', 'Task identity on replace: reused_identity|new|skipped_already_exported|disabl`

**`OMI_ENRICHMENT_EARLY_ABORT_TOTAL`** = `Counter('omi_enrichment_early_abort_total', 'Enrichment revision checkpoints: stage=pre_notes|pre_persist, outcome=super`

**`OMI_ACTION_ITEM_REFRESH_TOTAL`** = `Counter('omi_action_item_refresh_total', 'Automatic refresh task preservation: kept_existing|added_new|transferred_from_`

**`OMI_ACTION_ITEM_EXTRACTION_DROPPED_TOTAL`** = `Counter('omi_action_item_extraction_dropped_total', 'Model-extracted tasks rejected by conservative guards: other_owner|`

**`CONVERSATION_SHAPE_SOURCES`** = `('live', 'sync', 'import', 'integration', 'desktop', 'unknown')`

**`CONVERSATION_DURATION_BUCKETS`** = `(5, 10, 15, 30, 60, 120, 300, 600, 1800, 3600, 14400)`

**`CONVERSATION_SEGMENT_BUCKETS`** = `(1, 2, 3, 5, 10, 20, 50, 100, 200, 500, 1000, 5000)`

**`OMI_CONVERSATION_DURATION_SECONDS`** = `Histogram('omi_conversation_duration_seconds', 'Wall-clock conversation duration (finished_at - started_at) at first dur`

**`OMI_CONVERSATION_SPEECH_SECONDS`** = `Histogram('omi_conversation_speech_seconds', 'Sum of transcript segment (end - start) at first durable completed persist`

**`OMI_CONVERSATION_SEGMENTS`** = `Histogram('omi_conversation_segments', 'Transcript segment count at first durable completed persist, by bounded source. `

**`TASK_WORKSTREAM_ASSOCIATION_TOTAL`** = `Counter('task_workstream_association_total', 'Canonical evidence association outcomes with bounded adjudication reasons'`

**`TASK_INTELLIGENCE_ATTRIBUTION_TOTAL`** = `Counter('task_intelligence_attribution_total', 'Privacy-safe task intervention, feedback, and outcome events', ['event',`

**`MEMORY_UNIVERSAL_READ_ORIGIN_TOTAL`** = `Counter('memory_universal_read_origin_total', 'Logical memory rows considered by the universal repository by physical or`

**`MEMORY_HISTORICAL_SUPPRESSION_TOTAL`** = `Counter('memory_historical_suppression_total', 'Historical rows suppressed by canonical identity or canonical state', ['`

**`LIST_READ_REQUEST_TOTAL`** = `Counter('list_read_requests_total', 'Bounded list GET read outcomes by route', ['route', 'outcome'])`

**`LIST_READ_DOCUMENTS_TOTAL`** = `Counter('list_read_documents_total', 'Documents scanned by bounded list GET reads by route', ['route'])`

**`LIST_READ_SECONDS`** = `Histogram('list_read_seconds', 'Wall-clock seconds spent in bounded list GET reads by route', ['route'])`

**`MEMORY_HISTORICAL_MATERIALIZATION_TOTAL`** = `Counter('memory_historical_materialization_total', 'Lazy historical-memory materialization outcomes', ['outcome'])`

**`AUTH_FLOW_EVENTS`** = `Counter('auth_flow_events_total', 'Auth flow events by provider, stage, outcome, sanitized failure class, and app build.`

**`AUTH_FLOW_DURATION_SECONDS`** = `Histogram('auth_flow_duration_seconds', 'Auth flow duration in seconds by provider and terminal state', ['provider', 'te`

**`OMI_BILLING_RENEWAL_OBSERVATIONS`** = `Counter('omi_billing_renewal_observations_total', 'Verified billing observation deliveries, not distinct invoices or att`

**`OMI_SUBSCRIPTION_EVENTS`** = `Counter('omi_subscription_events_total', 'Stripe subscription lifecycle events observed via webhook. Counts webhook deli`

**`OMI_NEW_BUYER_CHECKOUT_REJECTED`** = `Counter('omi_new_buyer_checkout_rejected_total', "Checkout-session rejections for a retired-plan price (Omi Pro, unlimit`

**`PUSHER_READY`** = `Gauge('pusher_ready', '1 = serving new traffic, 0 = draining')`

**`PUSHER_DRAIN_IN_PROGRESS`** = `Gauge('pusher_drain_in_progress', '1 = drain initiated, readiness closed')`

**`OMI_SYNC_JOB_POLL_REQUESTS_TOTAL`** = `Counter('omi_sync_job_poll_requests_total', 'Authenticated GET /v2/sync-local-files/{job_id} requests, including rejecte`

**`OMI_SYNC_JOB_POLL_COHORT_REQUESTS_TOTAL`** = `Counter('omi_sync_job_poll_cohort_requests_total', 'Sync job-status polls by stable backoff cohort; cohort is limited to`

**`OMI_SYNC_JOB_POLL_ACTIVE_UPLOADERS`** = `Gauge('omi_sync_job_poll_active_uploaders', 'Distinct authenticated UIDs with a nonterminal sync job poll in the last fi`

**`OMI_SYNC_JOB_COMPLETION_TO_FIRST_TERMINAL_READ_SECONDS`** = `Histogram('omi_sync_job_completion_to_first_terminal_read_seconds', 'Seconds from sync job completion to its first termi`

**`OMI_SYNC_JOB_POLL_THROTTLED_TOTAL`** = `Counter('omi_sync_job_poll_throttled_total', 'GET /v2/sync-local-files/{job_id} requests rejected by the per-UID poll ce`

**`OMI_ACTION_ITEMS_LIST_THROTTLED_TOTAL`** = `Counter('omi_action_items_list_throttled_total', 'GET /v1/action-items requests rejected with 429 by a list ceiling', ['`

**`OMI_ACTION_ITEMS_LIST_CACHE_TOTAL`** = `Counter('omi_action_items_list_cache_total', 'GET /v1/action-items list responses by cache outcome (a hit or not_modifie`

**`OMI_ACTION_ITEMS_LIST_REFUSED_TOTAL`** = `Counter('omi_action_items_list_refused_total', 'GET /v1/action-items requests classified as the stale Windows build. dec`

**`_ACTION_ITEMS_LIST_REFUSED_CLIENTS`** = `frozenset({'stale_windows'})`

**`_ACTION_ITEMS_LIST_REFUSED_DECISIONS`** = `frozenset({'allow', 'refuse'})`

**`OMI_CONVERSATION_SPEAKER_RESOLUTION_TOTAL`** = `Counter('omi_conversation_speaker_resolution_total', 'Conversation-wide speaker resolution runs by outcome', ['outcome']`

**`OMI_CONVERSATION_SPEAKER_RESOLUTION_REASONS_TOTAL`** = `Counter('omi_conversation_speaker_resolution_reasons_total', 'Conversation-wide speaker resolution runs by outcome and b`

**`OMI_CONVERSATION_NOTE_PRESENTATION_TOTAL`** = `Counter('omi_conversation_note_presentation_total', 'Generated conversation-note presentation contract outcomes', ['outc`

**`OMI_CONVERSATION_SPEAKER_RESOLUTION_VOICES`** = `Histogram('omi_conversation_speaker_resolution_voices', 'Speaker ids before and after conversation-wide resolution', ['s`


## Functions

### `audio_timeline_send_path_label(send_path: str | None) -> str`

### `audio_timeline_past_send_bucket(seconds: float | None) -> str`

### `audio_timeline_provider_label(provider: str | None) -> str`

### `record_lazy_desktop_deferral(*, event: str) -> None`

Never raises: observability must not change a persistence or enrichment outcome.

### `record_conversation_relevance(*, trigger: str, verdict: str, decided_by: str, reason: str) -> None`

Never raises: observability must not change a processing outcome.

### `record_relevance_circuit_state(arm: str, state: str) -> None`

### `record_relevance_scorer_outcome(outcome: str, *, arm: str = 'jev') -> None`

### `record_jev_decision(*, lane: str, outcome: str, latency_seconds: float) -> None`

Never raises: observability must not change a decision.

### `register_listen_finalization_summary_metrics() -> None`

Expose Firestore-derived gauges only after a successful summary is ready.

### `record_action_items_list_throttled(*, client: str, policy: str) -> None`

### `record_action_items_list_refused(*, client: str, decision: str) -> None`

client: stale_windows. decision: allow | refuse. Unknown values collapse to other.

### `record_action_items_list_cache(outcome: str) -> None`

outcome: hit | not_modified | miss | bypass | unavailable.

### `metrics_response() -> 'Response'`

### `start_metrics_sidecar_server() -> None`

Expose the process registry only on loopback for the Cloud Run sidecar.

### `stop_metrics_sidecar_server() -> None`
