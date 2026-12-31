# `database.privacy_check_metrics`

<small>`database/privacy_check_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/privacy_check_metrics.py)</small>

Privacy decisions and session census with closed, identifier-free labels.

**`FAMILIES`** = `frozenset({'batch', 'external', 'tombstone', 'deletion_marker'})`

**`REASONS`** = `frozenset({'allow', 'account_deleted', 'account_missing', 'data_protection_changed', 'privacy_generation_changed', 'conv`

**`CHECKS`** = `Counter('privacy_checks_total', 'Privacy check decisions', ['family', 'mode', 'reason', 'plan_group'])`

**`CALLS`** = `Counter('privacy_check_calls_total', 'Privacy check calls including invalid inputs', ['family', 'mode'])`

**`ACCOUNT_AUTHORITY_WRITES`** = `Counter('omi_batch_pipeline_account_privacy_writes_total', 'Committed account authority writes observed by the Firestore`

**`READS`** = `Counter('privacy_check_reads_total', 'Privacy document reads issued', ['family', 'mode', 'result', 'plan_group'])`

**`WALKS`** = `Counter('privacy_conversations_walked_total', 'Distinct conversation documents walked per check', ['mode'])`

**`DECISION_MISMATCH`** = `Counter('privacy_decision_mismatch_total', 'Live and candidate privacy decisions disagree', ['family', 'reason'])`

**`COMPARISONS`** = `Counter('privacy_decision_comparison_total', 'Live/candidate comparisons with identifier-free cache evidence', ['family'`

**`SHADOW_CHECKS`** = `Counter('privacy_shadow_checks_total', 'Privacy shadow comparisons', ['family', 'result'])`

**`OWNER_COMPARISONS`** = `Counter('privacy_owner_comparison_total', 'Owner candidate comparisons by bounded transactional call shape', ['shape', '`

**`OWNER_SHADOW_ERRORS`** = `Counter('privacy_owner_shadow_error_total', 'Owner candidate failures by bounded call shape and exception class', ['shap`

**`MEMO_REQUESTS`** = `Counter('privacy_memo_requests_total', 'Candidate decision reuse', ['family', 'result'])`

**`NEGATIVE_LOOKUPS`** = `Counter('privacy_negative_lookup_total', 'Token-certified NOT_FOUND lookup cache outcomes', ['collection', 'mode', 'resu`

**`TTL_BOUND_SECONDS`** = `60.0`

**`MEMO_INELIGIBLE`** = `Counter('privacy_memo_ineligible_total', 'Batch privacy decisions the attempt memo could not certify, by reason and call`

**`_INELIGIBLE_CALLERS`** = `frozenset({'database.batch_pipeline_projection', 'database.batch_pipeline_projection_session', 'database.batch_pipeline_`

**`_PRIVACY_MODULES`** = `frozenset({'database.batch_pipeline_privacy', 'database.privacy_check_metrics'})`

**`TTL_CACHE`** = `Counter('privacy_ttl_cache_total', '60s-bounded privacy decision reuse (hit, miss, store)', ['family', 'result'])`

**`CENSUS`** = `Histogram('privacy_session_cycle_operations', 'Operations in each completed 60 second session interval', ['plane', 'fami`

**`_READ_CALLERS`** = `{'batch': 'database.batch_pipeline_privacy:read', 'external': 'database.legal_holds:external_write_fence', 'tombstone': `

**`_LOG_LOCK`** = `threading.Lock()`

**`_LOG_AT`** = `{}`

**`TTL_KILL`** = `Gauge('privacy_ttl_cache_disabled', '1 when the privacy decision cache kill switch is set or unreadable')`

**`TTL_SWITCH_READS`** = `Counter('privacy_ttl_cache_switch_reads_total', 'Actual privacy kill-switch polls by closed read outcome', ['result'])`


## class `_BatchPlan` *(internal)*

Decorators: `dataclass`

- **`uid`** = `str | None`
- **`group`** = `str`
- **`reads`** = `Counts`

## class `DecisionEvidence`

Decorators: `dataclass`

- **`source`** = `str`
- **`age`** = `float | None`
- **`certification`** = `str`
- **`token_seen`** = `bool`
- **`token`** = `object`
- **`generation`** = `object`
- **`markers`** = `dict`

### `cached(self, payload, age)`

## class `SessionCensus`

### `__init__(self, plane)`

### `flush(self)`

## Functions

### `plan_group(plan)`

Explicit meter allowlist; legacy 'free' follows database.users normalization.

### `observe_batch_plan(plan)`

Consume only the user snapshot the authority walk already needed.

### `with_batch_plan(function)`

### `evidence_scope(evidence)`

`@contextmanager`

### `current_evidence()`

### `observe_snapshot(reference, snapshot, family)`

### `version_relation(left, right)`

### `age_bucket(age)`

### `comparison_labels(live, candidate)`

### `decision(family, reason = 'allow', *, uid = None)`

### `called(family)`

### `ttl_kill_state(disabled)`

### `ttl_switch_read(result)`

### `ttl_result(family, result)`

### `memo_ineligible(reason)`

Count why a batch decision skipped the attempt memo, attributed to the first non-privacy frame.

### `memo_result(family, result)`

### `negative_lookup(collection, mode, result)`

### `read_snapshot(family, reference, *, read_budget = None, uid = None, **kwargs)`

Count issued reads, including failures, without inspecting paths or payloads.

### `current_read_caller()`

Only the closed names above may override SDK attribution.

### `walked()`

### `mode_scope(mode)`

`@contextmanager`

### `compare(family, live, candidate, *, cached_age = None, live_evidence = None, candidate_evidence = None)`

Emit only closed labels, never raw versions, paths or exception text.

TTL is an upper bound, never permission for a stale ALLOW. Version fields
describe live versus candidate observations, not raw token values. A marker
change is known only when both sides observed the same marker (including
a cached observation); token rotation alone does not prove marker change.

### `shadow_error(family)`

### `flush_session_census()`

### `reset_session_census()`

Start the first full interval after session bootstrap has completed.

### `session_memo()`

### `with_session_census(plane)`

### `owner_comparison(shape, result, source)`

Counts only: evidence that each newly eligible path actually compared.

### `owner_shadow_error(shape, error)`

Classify without exception messages, custom type names, paths or payloads.

## Internal functions

### `_plan_label(family, uid)`

### `_family(value)`

### `_reason(value)`

### `_count(family, kind)`

### `_read_result(family, result, *, uid = None)`

### `async _pusher_census_ticks(holder, stopped)`

### `_pusher_census_done(task)`
