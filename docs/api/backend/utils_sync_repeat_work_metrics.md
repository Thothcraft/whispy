# `utils.sync.repeat_work_metrics`

<small>`utils/sync/repeat_work_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/repeat_work_metrics.py)</small>

Content-free joins. IDs are hashed in logs and never Prometheus labels.

**`P`** = `ParamSpec('P')`

**`R`** = `TypeVar('R')`

**`FEATURES`** = `Counter('omi_repeat_work_features_total', 'Feature invocations and exact successful reuse', ['feature', 'outcome'])`

**`CALLS`** = `Counter('omi_repeat_work_llm_calls_total', 'Observed LangChain calls in conversation scope', ['outcome'])`

**`PHASE_A_CALLS`** = `Counter('omi_conversation_llm_calls_total', 'Observed calls by bounded feature in conversation scope', ['feature', 'outc`

**`SURVIVOR_REFRESHES`** = `Counter('omi_episode_survivor_refreshes_total', 'Actual survivor processing attempts; episode joins are in content-free `

**`LLM_FEATURES`** = `frozenset({'app_generator', 'app_integrations', 'chat', 'conv_action_items', 'conv_apps', 'conv_discard', 'conv_folder',`

**`FINALS`** = `Counter('omi_repeat_work_finalizations_total', 'Durable conversation revisions; join logs for distinct survivors')`

**`PLAYBACK_WRITES`** = `Counter('omi_playback_writes_total', 'Playback write decisions', ['outcome'])`

**`PLAYBACK_BUILDS`** = `Counter('omi_playback_artifacts_total', 'Playback artifact work', ['representation', 'outcome'])`

**`PLAYBACK_LOCK_CONTENTION`** = `Counter('omi_sync_playback_lock_contention_total', 'Conversation merge freshness checks while locked', ['outcome'])`

**`PLAYBACK_BUILD_SECONDS`** = `Histogram('omi_playback_build_seconds', 'Cold playback build duration', ['representation'], buckets=(0.1, 1, 3, 5, 10, 2`

**`DEMAND_PLAYBACK_OUTCOMES`** = `frozenset({'built', 'exists', 'superseded', 'unavailable', 'failed_final', 'retry', 'locked', 'destructive_deferred', 's`

**`_DEMAND_STATUS_OUTCOMES`** = `{'done': 'built', 'deferred': 'destructive_deferred'}`

**`PLAYBACK_READY_SECONDS`** = `Histogram('omi_playback_demand_to_ready_seconds', 'First demand enqueue to artifact ready, including queue/retry time', `


## Functions

### `record_demand_playback_outcome(payload: Any, response_body: bytes | None) -> None`

Count one on-demand audio-merge response; ``None`` body means an unhandled exception.

### `record_feature(uid: str, conversation: object, feature: str, outcome: str) -> None`

### `record_final(uid: str, conversation: object) -> None`

### `record_llm_call(outcome: str, feature: str = 'other', *, direct: bool = False) -> None`

### `record_survivor_refresh(uid: str, conversation_id: str, episode_id: str | None) -> None`

### `conversation_scope(function: Callable[P, R]) -> Callable[P, R]`

### `record_playback_ready(payload: dict[str, Any], representation: str) -> None`

### `bind_generation(uid: str, conversation_id: str | None, revision: int | None = None) -> None`

Bind ingress calls to the ID chosen before notes run, without storing content.

## Internal functions

### `_join(uid: str, conversation: object, event: str, feature: str = 'none', outcome: str = 'success') -> None`
