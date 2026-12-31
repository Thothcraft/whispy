# `utils.task_intelligence.fixture_runner`

<small>`utils/task_intelligence/fixture_runner.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/task_intelligence/fixture_runner.py)</small>

Hermetic runners for versioned task-intelligence fixtures.

**`_EXTRACTION_LOGGER`** = `logging.getLogger('utils.llm.conversation_processing')`

**`_ADJUDICATION_LOGGER`** = `logging.getLogger('utils.llm.wake_word_adjudication')`

**`KNOWN_TEST_ADAPTERS`** = `frozenset(TEST_ADAPTERS)`


## class `_LiveEvaluationFailureCapture(logging.Handler)` *(internal)*

### `__init__(self) -> None`

### `emit(self, record: logging.LogRecord) -> None`

## Functions

### `transcript_capture_v2(payload: dict[str, Any]) -> NormalizedSignals`

### `screen_capture_v2(payload: dict[str, Any]) -> NormalizedSignals`

### `direct_command_contract(payload: dict[str, Any]) -> NormalizedSignals`

### `legacy_reconciliation_contract(payload: dict[str, Any]) -> NormalizedSignals`

### `run_capture_case(case: dict[str, Any], modality: str) -> CapturePolicyResult`

### `run_recorded_association_case(case: dict[str, Any]) -> dict[str, Any]`

Validate and return a recorded adjudicator result for hermetic CI.

### `validate_ranking_selection(case: dict[str, Any], selected: list[str]) -> list[str]`

Return bounded fixture-contract violations for recorded and live judgments.

### `run_recorded_ranking_case(case: dict[str, Any]) -> list[str]`

Apply production shortlist gates before accepting a recorded judgment.

### `run_fixture_suite(*, capture: dict[str, Any], association: dict[str, Any], ranking: dict[str, Any]) -> dict[str, Any]`

### `run_live_wake_word_evaluation(capture: dict[str, Any], *, trials: int, extractor: ActionItemExtractor, adjudicator: WakeWordAdjudicator) -> dict[str, Any]`

Run realistic conversations through baseline, marker-only, and conjunction-gate arms.

### `run_live_wake_word_discard_evaluation(capture: dict[str, Any], *, trials: int, discarder: ConversationDiscarder) -> dict[str, Any]`

Run short paired transcripts through the supplied production discard gate.

## Internal functions

### `_capture_stub_output(payload: dict[str, Any], *, modality: str) -> NormalizedSignals`

Normalize the recorded output of one modality-specific extraction adapter.

### `_fixture_ranking_subject(subject: dict[str, Any], *, device_id: str | None) -> recommendations.EvaluationSubject`

### `_item_result(item: Any) -> dict[str, Any]`

### `_extract_for_live_evaluation(extractor: ActionItemExtractor, *args: Any, **kwargs: Any) -> list[Any]`

Turn the production extractor's fail-open [] into an explicit eval failure.

### `_fixture_segment_value(segment: Mapping[str, Any], field: str) -> Any`

### `_case_segments(case: dict[str, Any]) -> list[dict[str, Any]]`

### `_render_fixture_transcript(segments: list[dict[str, Any]], matched_segment_ids: set[str]) -> str`

Mirror the production compact renderer (SCA-454): [segment-id cluster] turn
headers with run-length keys. Fixture speaker labels derive the cluster ids;
identity itself rides the speaker_labels payload, as in production.

### `_speaker_labels(segments: list[dict[str, Any]]) -> list[dict[str, str]]`

### `_adjudicate_for_live_evaluation(adjudicator: WakeWordAdjudicator, **kwargs: Any) -> WakeWordAdjudication`

### `_effective_capture_kind(signals: Any) -> str | None`

### `_score_items(items: list[Any], gate: WakeWordCaptureGate | None) -> list[dict[str, Any]]`

### `_ambient_set(items: list[dict[str, Any]], matched_segment_ids: set[str]) -> set[tuple[Any, ...]]`

### `_ambient_policy_distribution(case_trials: list[dict[str, Any]], arm: str, matched_segment_ids: set[str]) -> list[dict[str, Any]]`

Aggregate policy outcomes across trials without comparing sampled wording.

### `_has_direct_outcome(items: list[dict[str, Any]], segment_id: str) -> bool`

True when a segment was scored as an explicit command.

INV-TASK-2 deleted ``create_direct``; an explicit command now proposes a
Candidate. The wake-word evaluation still needs to know whether an arm
treated a segment as a command, which is what the adjudicator is for.

### `_verdict_for_segment(adjudication: WakeWordAdjudication, segment_id: str) -> list[str]`

### `_evaluate_three_arms(case: dict[str, Any], arms: dict[str, list[dict[str, Any]]], adjudication: WakeWordAdjudication, matched_segment_ids: set[str]) -> dict[str, Any]`

### `_rate(numerator: int, denominator: int) -> float | None`

### `_discard_for_live_evaluation(discarder: ConversationDiscarder, *args: Any, **kwargs: Any) -> bool`

Turn the production discarder's fail-open False into an explicit eval failure.
