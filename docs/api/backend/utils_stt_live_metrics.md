# `utils.stt.live_metrics`

<small>`utils/stt/live_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/live_metrics.py)</small>

Bounded live-chain and windowed TDT metrics, collected by the listen scrape.

**`DEMAND_LANE_SECONDS`** = `Counter('omi_listen_live_lane_seconds_total', 'Listen wall time on the actual serving lane', ['lane', 'reason', 'demand_`

**`DEMAND_SWITCHES`** = `Counter('omi_listen_live_lane_switches_total', 'Adopted listen lane changes, including demand handovers and fallbacks', `

**`PAID_SPILLOVER_ADMISSIONS`** = `Counter('omi_stt_paid_spillover_admissions_total', 'Fleet paid router spillover budget decisions', ['provider', 'outcome`

**`NO_TEXT_RESCUE_AUDIO`** = `Counter('omi_stt_no_text_rescue_audio_seconds_total', 'Paid audio admitted during bounded progress rescue', ['provider']`

**`NO_TEXT_RESCUE_OUTCOME`** = `Counter('omi_stt_no_text_rescue_total', 'Bounded no-text rescue intervals and successor proof', ['outcome'])`

**`REPLAY_WALL`** = `Histogram('omi_stt_replay_wall_seconds', 'Elapsed prefix replay time', ['source', 'successor'], buckets=(0.1, 1, 5, 10, `

**`REPLAY_AUDIO`** = `Counter('omi_stt_replay_audio_seconds_total', 'Replay audio admitted', ['source', 'successor'])`

**`REPLAY_QUEUE_HIGH_WATER`** = `Histogram('omi_stt_replay_queue_high_water', 'Maximum adapter queue items during replay', ['source', 'successor'], bucke`

**`REPLAY_SKIPPED`** = `Counter('omi_stt_replay_skipped_seconds_total', 'Unanswered audio skipped by replay wall budget', ['source', 'successor'`

**`REPLAY_CLOSED`** = `Counter('omi_stt_replay_successor_closed_total', 'Successor deaths during replay', ['source', 'successor'])`

**`TAIL_CATCHUP`** = `Counter('omi_stt_live_tail_catchup_seconds_total', 'Live tail audio delivered above the endpoint sustained rate to drain`

**`RECOVERY_ATTEMPTS`** = `Counter('omi_stt_recovery_attempts_total', 'Actual live recovery dials by dead provider family and attempted successor f`

**`LIVE_SESSION_TERMINAL_AFTER_TEXT`** = `Counter('omi_live_session_terminal_after_text_total', 'Live sessions closed with a terminal STT failure after a transcri`

**`WINDOW_ACTIVE`** = `Gauge('omi_stt_window_sessions_active', 'Admitted windowed TDT sessions')`

**`WINDOW_CAP`** = `Gauge('omi_stt_window_sessions_capacity', 'Process windowed TDT session cap')`

**`WINDOW_ADMISSION`** = `Counter('omi_stt_window_admissions_total', 'Window admission decisions', ['outcome'])`

**`WINDOW_PRESSURE_REFRESH`** = `Counter('omi_stt_window_batch_pressure_refresh_total', 'Batch pressure fleet refresh outcomes', ['outcome'])`

**`WINDOW_PRESSURE_FETCH_FAILURE`** = `Counter('omi_stt_window_batch_pressure_fetch_failures_total', 'Batch pressure fetch failures by bounded cause', ['cause'`

**`WINDOW_PRESSURE_PROGRESS_TIME`** = `Gauge('omi_stt_window_batch_pressure_progress_timestamp_seconds', 'Unix time of sampler start or last valid replica resp`

**`WINDOW_PRESSURE_REPLICAS`** = `Gauge('omi_stt_window_batch_pressure_replicas', 'Fresh and DNS-ready GPU replicas for window admission', ['state'])`

**`WINDOW_PRESSURE_REFUSAL`** = `Counter('omi_stt_window_batch_pressure_refusals_total', 'Window batch pressure refusals', ['reason'])`

**`WINDOW_POSTS`** = `Counter('omi_stt_window_posts_total', 'Window POST outcomes', ['outcome'])`

**`WINDOW_REPLICA_ATTEMPTS`** = `Counter('omi_stt_window_replica_attempts_total', 'Direct GPU pod POST attempts with bounded causes', ['outcome'])`

**`WINDOW_LATENCY`** = `Histogram('omi_stt_window_post_seconds', 'Window POST latency', buckets=(0.1, 0.5, 1, 2, 4, 8, 15))`

**`SHAPE_FIRST_TEXT`** = `Histogram('omi_stt_shape_first_text_seconds', 'First VAD speech to emitted text, pinned shape experiment arm', ['arm'], `

**`SHAPE_POST`** = `Histogram('omi_stt_shape_post_seconds', 'Window POST wall latency, actual shape destination', ['arm'], buckets=(0.1, 0.5`

**`SHAPE_OUTCOME`** = `Counter('omi_stt_shape_posts_total', 'Window POST result by actual destination', ['arm', 'outcome'])`

**`SHAPE_OUTCOMES`** = `frozenset({'success', 'empty', 'error', 'queue_timeout', 'cancelled'})`

**`SHAPE_SESSIONS`** = `Counter('omi_stt_shape_sessions_total', 'Admitted window legs by pinned experiment arm', ['arm'])`

**`SHAPE_INFLIGHT`** = `Gauge('omi_stt_shape_posts_inflight', 'Accepted listener POSTs by shape destination', ['arm'])`

**`WINDOW_FIRST_TEXT`** = `Histogram('omi_stt_window_first_text_seconds', 'Wall seconds from first VAD speech sent to first nonempty windowed trans`

**`WINDOW_SESSION_OUTCOME`** = `Counter('omi_stt_window_session_outcome_total', 'Windowed sessions with VAD speech', ['outcome', 'reason'])`

**`WINDOW_REPLAY_SAFE_TRIMS`** = `Counter('omi_stt_window_replay_safe_trims_total', 'Window replay ring trims through emitted anchors or speech-free captu`

**`NONWINDOW_REPLAY_SETTLES`** = `Counter('omi_stt_nonwindow_replay_settles_total', 'Non-window replacement legs that settled horizon-aged quiet replay ca`

**`SESSION_LOCAL_EXCLUSION_RELEASES`** = `Counter('omi_stt_session_local_exclusion_releases_total', 'Providers re-admitted to a session after a successor was adop`

**`SAME_TARGET_RETRIES`** = `Counter('omi_stt_same_target_retries_total', 'One jittered same-target retry after a connection-level failure (path=conn`

**`COST_ESCAPE_VOTES`** = `Counter('omi_stt_cost_routing_escape_votes_total', 'Trial votes admitted from outside the re-entry cohort because no sta`

**`WINDOW_REPLAY_CUT_REQUESTS`** = `Counter('omi_stt_window_replay_cut_requests_total', 'Coalesced requests to cut a held TDT tail under capture-ring pressu`

**`WINDOW_REPLAY_CUT_PERFORMED`** = `Counter('omi_stt_window_replay_cut_performed_total', 'Requested cuts that emit a forced tail and advance the replay anch`

**`WINDOW_REPLAY_CUT_SKIPPED`** = `Counter('omi_stt_window_replay_cut_skipped_total', 'Requested cuts deferred at request time or not performed on a POST r`

**`WINDOW_STRANDED_FLUSHES`** = `Counter('omi_stt_window_stranded_flushes_total', 'Long-silence fragment flush attempts and answers', ['outcome'])`

**`WINDOW_CANARY_OUTCOME`** = `Counter('omi_stt_window_canary_transcript_outcome_total', 'Listen transcript outcome by stable window allocation arm', [`

**`COST_CANARY_OUTCOME`** = `Counter('omi_stt_cost_routing_canary_outcome_total', 'Managed listen transcript outcome by router allocation at initiali`

**`WINDOW_CONTEXT`** = `Histogram('omi_stt_window_context_seconds', 'Posted TDT context duration', buckets=(3, 6, 9, 12, 18, 24, 30))`

**`WINDOW_FORCED_CUTS`** = `Counter('omi_stt_window_forced_cuts_total', 'Window POSTs that cut an unfinished segment at max context or replay-ring p`

**`WINDOW_HEAD_RECOVERIES`** = `Counter('omi_stt_window_head_recoveries_total', 'Window POSTs whose skipped leading speech was re-posted on its own', ['`

**`WINDOW_DECODER_LOOPS`** = `Counter('omi_stt_window_decoder_loops_total', 'Repeated-phrase decoder loops collapsed out of windowed TDT segments')`

**`WINDOW_EMISSION_DROPS`** = `Counter('omi_stt_window_emission_drops_total', 'Windowed TDT segments dropped instead of emitted at a fabricated positio`

**`CONNECT_BACKOFF`** = `Counter('omi_stt_connect_backoff_total', 'Per-target connect-refusal backoff decisions at the configured live chain conn`

**`CHAIN_EXHAUSTED`** = `Counter('omi_stt_chain_exhausted_total', 'Configured live chains that could not serve', ['demand_cohort'])`

**`LEG_ATTEMPTS`** = `Counter('omi_stt_leg_attempts_total', 'Configured-chain connection results', ['to_mode', 'outcome'])`

**`REPLAY_SECONDS`** = `Counter('omi_stt_replay_seconds_total', 'Live STT audio replayed after reconnect', ['provider'])`

**`LANGUAGE_CONSTRAINT`** = `Counter('omi_stt_language_constraint_total', 'Language information sent on live STT connections', ['provider', 'constrai`

**`OUTPUT_LANGUAGE_SEGMENTS`** = `Counter('omi_stt_output_language_segments_total', 'Finalized live STT segment language conformance', ['provider', 'prima`

**`LEG_TRANSCRIPT_OUTCOME`** = `Counter('omi_stt_leg_transcript_outcome_total', 'Provider leg outcome after VAD speech; text must arrive within the conf`

**`ROUTING_DECISION`** = `Counter('omi_stt_routing_decisions_total', 'Health-weighted routing decisions', ['outcome'])`

**`FLEET_HEALTH_WRITE_DROPPED`** = `Counter('omi_stt_fleet_health_write_dropped_total', 'Fleet-health Redis writes dropped before persistence by bounded pat`

**`FLEET_HEALTH_WRITE_ATTEMPTED`** = `Counter('omi_stt_fleet_health_write_attempted_total', 'Fleet-health Redis write attempts by bounded path and kind', ['wr`

**`FLEET_HEALTH_WRITE_WRITTEN`** = `Counter('omi_stt_fleet_health_write_written_total', 'Fleet-health writes acknowledged by Redis by bounded path and kind'`

**`ROUTING_DECISION_LATENCY`** = `Histogram('omi_stt_routing_decision_seconds', 'Time spent choosing the eligible live STT order without network operation`

**`COST_DECISION`** = `Counter('omi_stt_cost_routing_decisions_total', 'Cost routing selections and skips', ['target', 'reason'])`

**`COST_BENCH`** = `Gauge('omi_stt_cost_routing_benched', 'Fleet target health bench', ['target'])`

**`COST_STAGE`** = `Gauge('omi_stt_cost_routing_stage', 'Pod view of global target stage: 0, 5, 25, 100; NaN unknown', ['target'])`

**`COST_SNAPSHOT_AT`** = `Gauge('omi_stt_cost_routing_snapshot_timestamp_seconds', 'Last complete Redis cost snapshot on this pod')`

**`COST_STATE_KNOWN`** = `Gauge('omi_stt_cost_routing_state_known', 'Whether this pod has evidence about global target health', ['target'])`

**`COST_EVENTS`** = `Counter('omi_stt_cost_routing_events_total', 'CAS health transitions by state scope', ['target', 'event', 'scope'])`

**`COST_ALL_DEGRADED`** = `Counter('omi_stt_cost_routing_all_degraded_total', 'Selections with every eligible target unhealthy', ['target'])`

**`COST_IGNORED_DEATHS`** = `Counter('omi_stt_cost_routing_ignored_deaths_total', 'Claimed socket deaths excluded by client departure, owner teardown`

**`COST_OBSERVATIONS`** = `Counter('omi_stt_cost_routing_observations_total', 'Classified cost health outcomes', ['target', 'outcome', 'reason'])`

**`COST_SETTLEMENTS`** = `Counter('omi_stt_cost_routing_settlements_total', 'Serving decisions requiring matching health observations', ['target',`

**`COST_EVIDENCE_ERRORS`** = `Counter('omi_stt_cost_routing_evidence_errors_total', 'Serving settlements whose health emission failed')`

**`COST_EMISSION_ACK_ERRORS`** = `Counter('omi_stt_cost_routing_emission_ack_errors_total', 'Emission acknowledgement errors only; does not validate class`

**`MANAGED_LEGS_OPENED`** = `Counter('omi_stt_managed_legs_opened_total', 'Managed connected legs handed off by the chain', ['target'])`

**`MANAGED_LEGS_SETTLED`** = `Counter('omi_stt_managed_legs_settled_total', 'Handed-off managed legs reaching terminal settlement', ['target'])`

**`MANAGED_LEGS_OPEN`** = `Gauge('omi_stt_managed_legs_open', 'Handed-off managed transports not yet released, independent of settlement', ['target`

**`COST_VOTES`** = `Counter('omi_stt_cost_routing_votes_total', 'Settled evidence applied or excluded by the shared gate', ['target', 'scope`

**`COST_SHADOW`** = `Counter('omi_stt_cost_routing_shadow_total', 'Proposed vs static primary', ['agreement', 'static_primary', 'proposed_pri`

**`COST_FAIL_OPEN`** = `Counter('omi_stt_cost_routing_fail_open_total', 'Configured-order router recovery', ['reason'])`

**`COST_NO_PERMITTED_TARGET`** = `Counter('omi_stt_cost_routing_no_permitted_target_total', 'Routing decisions with no permitted live STT target')`

**`COST_LANGUAGE_STATE`** = `Counter('omi_stt_cost_routing_language_state_total', 'Global vs language target health disagreements observed at selecti`

**`PROVIDER_FAMILIES`** = `('parakeet', 'modulate', 'soniox', 'deepgram', 'unknown')`

**`SONIOX_SILENCE_GAP_BUCKETS`** = `(2, 4, 5, 6, 8, 10, 12, 15, 20, 30, 45, 60, 120, 300, 900)`


## class `SonioxIdleMetrics(NamedTuple)`

- **`closes`** = `Counter`
- **`reopens`** = `Counter`
- **`latency`** = `Histogram`
- **`failures`** = `Counter`
- **`avoided`** = `Counter`
- **`closes_by_trigger`** = `Counter`
- **`drains`** = `Counter`
- **`close_refusals`** = `Counter`
- **`silence_gaps`** = `Histogram`

## Functions

### `bounded_shape_outcome(outcome: str) -> str`

### `safe_counter_increment(counter: Any, *, metric_name: str, **labels: str) -> None`

Record best-effort telemetry without allowing instrumentation to affect serving.

### `record_fleet_health_write_attempted(*, write_path: str, kind: str) -> None`

### `record_fleet_health_write_written(*, write_path: str, kind: str) -> None`

### `record_fleet_health_write_dropped(*, write_path: str, kind: str, reason: str) -> None`

### `provider_family(name: object) -> str`

### `soniox_idle_metrics() -> SonioxIdleMetrics`

Register only when an enabled Soniox socket is constructed.
