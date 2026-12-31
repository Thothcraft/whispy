# `utils.dream_metrics`

<small>`utils/dream_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/dream_metrics.py)</small>

Count-only Dream harness health with bounded labels; no owner or content labels.

**`PASSES`** = `Counter('omi_dream_pass_total', 'Dream terminal outcomes', ['status', 'error_type'])`

**`TOKENS`** = `Counter('omi_dream_tokens_total', 'Observed billable Dream tokens')`

**`SESSION_TOKENS`** = `Histogram('omi_dream_session_tokens', 'Observed model tokens per owner size bucket', ['bucket'], buckets=(1000, 5000, 10`

**`TURNS`** = `Counter('omi_dream_turns_total', 'Dream reasoning turns')`

**`TOOLS`** = `Counter('omi_dream_tool_total', 'Dream tool calls', ['tool'])`

**`REJECTED`** = `Counter('omi_dream_rejected_total', 'Immediate proposal rejection reasons', ['reason'])`

**`RESUBMITS`** = `Counter('omi_dream_resubmits_succeeded_total', 'Rejected proposals successfully restaged')`

**`DECISIONS`** = `Counter('omi_dream_verifier_total', 'Independent verifier decisions', ['decision'])`

**`APPLIED`** = `Counter('omi_dream_applied_total', 'Journaled verified changes', ['kind'])`

**`UNDO`** = `Counter('omi_dream_undo_total', 'Applied changes undone', ['kind'])`

**`CACHE`** = `Counter('omi_dream_cache_tokens_total', 'Reported cache usage; unknown is separate', ['status'])`

**`CANARY`** = `Counter('omi_dream_canary_total', 'Synthetic harness outcomes', ['status', 'stage'])`

**`ABANDONED`** = `Counter('omi_dream_abandoned_total', 'Stale owner leases reclaimed')`

**`ERROR_TYPES`** = `{'TimeoutError', 'ValueError', 'ValidationError', 'RuntimeError', 'PreTokenFailure', 'CapacityWait', 'ReadError', 'ReadT`

**`LEGACY_ERROR_CODES`** = `frozenset({'dream_reasoning_budget', 'dream_sample_plan', 'dream_triage_budget', 'dream_unknown_cluster', 'dream_unknown`

**`BASE_VALUE_ERROR_CODES`** = `LEGACY_ERROR_CODES | frozenset(CONFLICT_CODES.values()) | frozenset(['dream_argument_budget', 'agent_person_already_merg`

**`DREAM_VALUE_ERROR_CODES`** = `BASE_VALUE_ERROR_CODES | frozenset((code.replace('dream_', 'agent_', 1) for code in BASE_VALUE_ERROR_CODES)) | {'agent_t`

**`OVERLAY_READ_FAILURES`** = `Counter('agent_overlay_read_failures_total', 'Original transcript rendered after projection failure')`


## Functions

### `error_code(exc)`

### `record_pass(report)`

### `record_reclaimed(age_s, size_bucket = None)`

### `record_undo(change)`
