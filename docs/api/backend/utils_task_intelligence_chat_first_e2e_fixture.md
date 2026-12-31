# `utils.task_intelligence.chat_first_e2e_fixture`

<small>`utils/task_intelligence/chat_first_e2e_fixture.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/task_intelligence/chat_first_e2e_fixture.py)</small>

Server-authoritative fixture state for the local Chat-first E2E bundle.

This module deliberately does not alter the normal Chat-first routes. The
harness writes only two fixed local/offline accounts using complete canonical
document and intent contracts, and returns no fixture text or entity data. Its
clock advance makes fixture deferrals due; production materialization continues
to read its normal wall clock.

**`_STATE_COLLECTION`** = `'chat_first_e2e_harness'`

**`_STATE_DOCUMENT`** = `'state'`

**`_GOAL_ID`** = `'chat-first-e2e-goal-v1'`

**`_SECONDARY_GOAL_ID`** = `'chat-first-e2e-secondary-goal-v1'`

**`_TASK_ID`** = `'chat-first-e2e-task-v1'`

**`_CAPTURE_ID`** = `'chat-first-e2e-capture-v1'`

**`_QUESTION_CONTINUITY_KEY`** = `'chat-first-e2e-question-v1'`

**`_COLD_START_CONTINUITY_KEY`** = `'cold-start:1'`


## class `ChatFirstE2EFixtureUnavailable(RuntimeError)`

The fixture route is unavailable outside its local/offline boundary.

## class `ChatFirstE2EFixtureIdentityError(RuntimeError)`

An authenticated account is not one of the isolated fixture users.

## class `ChatFirstE2EFixtureNotPrepared(RuntimeError)`

An advance/snapshot request arrived before a fixture prepare call.

## Functions

### `fixture_uid_for_case(fixture_case: ChatFirstE2EFixtureCase) -> str | None`

Resolve a case to the only account it may mutate.

### `prepare_fixture(uid: str, *, fixture_case: ChatFirstE2EFixtureCase, firestore_client: Any = None) -> ChatFirstE2EFixtureSnapshot`

Atomically reset the fixed fixture rows and write one coherent scenario.

### `advance_fixture_clock(uid: str, *, seconds: int, firestore_client: Any = None) -> ChatFirstE2EFixtureSnapshot`

Advance fixture deferrals without adding a clock branch to normal Chat.

The desktop still calls the real materialization endpoint.  This harness
operation only moves its own pending deferrals to immediately due, so the
production wall-clock code releases them through the existing store.

### `snapshot_fixture(uid: str, *, firestore_client: Any = None) -> ChatFirstE2EFixtureSnapshot`

Read the harness's bounded outcomes without exposing fixture content.

### `is_control_unreachable(uid: str, *, firestore_client: Any = None) -> bool`

Return whether the real control route must simulate a local outage.

This is intentionally an input to the normal control endpoint only for a
prepared fixture account in a local/offline process.  It is not a derived
capability and it cannot be reached in any deployable server route table.

## Internal functions

### `_require_harness(uid: str) -> None`

### `_state_ref(uid: str, *, firestore_client: Any)`

### `_user_ref(uid: str, *, firestore_client: Any)`

### `_entity_refs(uid: str, *, firestore_client: Any) -> dict[str, Any]`

### `_existing_feature_refs(uid: str, *, firestore_client: Any) -> list[Any]`

List only the fixture account's replaceable proactive rows before reset.

### `_unique_document_refs(refs: list[Any]) -> list[Any]`

Avoid sending duplicate deletes for deterministic rows in one commit.

### `_expected_shell(fixture_case: ChatFirstE2EFixtureCase) -> ChatFirstE2EExpectedShell`

### `_control_endpoint_mode(fixture_case: ChatFirstE2EFixtureCase) -> ChatFirstE2EControlEndpointMode`

### `_control_for_case(fixture_case: ChatFirstE2EFixtureCase) -> TaskWorkflowControl`

### `_goal_payload(*, goal_id: str, title: str, focused: bool, now: datetime) -> dict[str, Any]`

Build the complete canonical storage shape for one fixture goal.

### `_task_payload(*, now: datetime) -> dict[str, Any]`

### `_question() -> QuestionCardSpec`

### `_question_intent(uid: str, *, now: datetime) -> ProactiveIntent`

### `_cold_start_intent(uid: str, *, now: datetime) -> ProactiveIntent`

### `_daily_opener_intent(uid: str, *, now: datetime) -> ProactiveIntent`

Build the same deterministic rich opener shape the normal route uses.

The fixture owns only canonical entities and a server-owned intent; the
mounted desktop still materializes this row through its ordinary kernel
receipt path. This gives the cohesive flow a real Goal link and task card
without inserting a desktop-local card.

### `_completed_rich_cold_start_intent(uid: str, *, now: datetime) -> ProactiveIntent`

Record the focused fixture's already-completed first-run exchange.

The question/deferral flow starts after ordinary first-run materialization
has finished.  Persisting the same deterministic cold-start row that the
real path would have delivered prevents an unrelated opener from taking
the Chat tail, while the question itself still uses the normal server
materialization and kernel-owned deferral path.

### `_snapshot_from_rows(uid: str, *, firestore_client: Any, prepared_state: dict[str, Any] | None = None) -> ChatFirstE2EFixtureSnapshot`
