# `utils.speaker_learning_jobs`

<small>`utils/speaker_learning_jobs.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/speaker_learning_jobs.py)</small>

Durable voice-learning retry coordinator for labeled conversations.

Finalization, sync, audio upload and reprocess schedule one fail-open pass
that claims the conversation's persisted learning jobs — committed atomically
with each label — and drives them to a terminal outcome. No task worker, no
queue: one coroutine with a per-pass job bound and a total deadline. The
process-local in-flight set only skips duplicate scheduling; storage is the
authority, so a restart between label and teaching loses nothing.

**`VOICE_LEARNING_JOB_MAX_PER_PASS`** = `5`

**`VOICE_LEARNING_RETRY_DEADLINE_SECONDS`** = `45`

**`VOICE_LEARNING_RETRY_MAX_IN_FLIGHT`** = `16`


## Functions

### `async run_speaker_learning_jobs(uid: str, conversation_id: str) -> None`

Claim and execute this conversation's durable learning jobs, oldest first.

### `async run_authorized_person_learning(uid: str, person_id: str, conversation_id: str, segment_ids: list, *, sample_rate: Optional[int] = None) -> str`

### `async run_authorized_owner_learning(uid: str, conversation_id: str, segment_ids: list, *, card_generation: Optional[int] = None) -> str`

### `schedule_reprocessed_learning(uid: str, processed_conversation: Any, background_tasks: Any, *, response: Any = None, receipt_applied: bool = False) -> Any`

Schedule durable learning for a successfully reprocessed conversation.

### `schedule_person_voice_learning_retry(uid: str, conversation_id: str) -> None`

Fail-open scheduling; a scheduling failure must never fail finalization.

### `schedule_person_voice_learning_retries(uid: str, response: Mapping[str, Any], fenced_key: str) -> None`

Schedule bounded retries for each conversation a sync response produced.

## Internal functions

### `async _finish(uid: str, conversation_id: str, job: Mapping[str, Any], outcome: str) -> None`

### `async _execute_job(uid: str, conversation_id: str, job: Mapping[str, Any]) -> str`

### `async _run_authorized_learning(uid: str, conversation_id: str, request: dict) -> str`

Persist the request's job, then claim and run exactly that job.

### `async _claim_authorized_learning(uid: str, conversation_id: str, request: dict) -> str`
