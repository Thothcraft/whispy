# `models.chat_first_e2e`

<small>`models/chat_first_e2e.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/chat_first_e2e.py)</small>

Strict, content-free contracts for the local Chat-first E2E harness.

## class `ChatFirstE2EFixtureCase(str, Enum)`

- **`enabled`** = `'enabled'`
- **`question`** = `'question'`
- **`disabled_control`** = `'disabled_control'`
- **`unreachable_control`** = `'unreachable_control'`
- **`cold_start`** = `'cold_start'`

## class `ChatFirstE2EControlEndpointMode(str, Enum)`

- **`reachable`** = `'reachable'`
- **`unreachable`** = `'unreachable'`

## class `ChatFirstE2EExpectedShell(str, Enum)`

- **`legacy`** = `'legacy'`
- **`chat_first`** = `'chat_first'`

## class `_StrictHarnessModel(BaseModel)` *(internal)*

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`

## class `ChatFirstE2EPrepareRequest(_StrictHarnessModel)`

- **`fixture_case`** = `ChatFirstE2EFixtureCase`

## class `ChatFirstE2EAdvanceRequest(_StrictHarnessModel)`

- **`seconds`** = `int`

## class `ChatFirstE2EFixtureSnapshot(_StrictHarnessModel)`

Shape-only observations. Product text and entity payloads never leave here.

- **`fixture_case`** = `ChatFirstE2EFixtureCase`
- **`fixture_revision`** = `int`
- **`expected_shell`** = `ChatFirstE2EExpectedShell`
- **`control_endpoint_mode`** = `ChatFirstE2EControlEndpointMode`
- **`advanced_seconds`** = `int`
- **`materialized_intent_count`** = `int`
- **`ready_intent_count`** = `int`
- **`proactive_intent_count`** = `int`
- **`pending_deferral_count`** = `int`
