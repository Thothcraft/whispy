# `capture_scenario.dart`

<small>`services/capture/scenarios/capture_scenario.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/scenarios/capture_scenario.dart)</small>

## class `CaptureScenarioDescriptor`

A named, versioned replay scenario. Ids are stable identifiers: runners,
CI selection and receipts reference them by string.

## class `CaptureScenarioTimelineEntry`

One entry in a scenario's failure/evidence timeline. Timestamps are
scenario-relative virtual time, not wall clock.

## enum `CaptureScenarioOutcome`

## class `CaptureScenarioResult`

The result of replaying one scenario against real production capture/WAL
objects. [observations] carries scenario-specific structured state (WAL
counts by status, uploaded byte totals, state-transition sequences); it is
evidence, not a pass claim — [outcome] records the runner's verdict.

## class `CaptureScenarioCatalog`

The six concrete recording-recovery schedules (plus their adverse variants)
that C3 replays through the production capture -> frame processing ->
file-backed WAL -> recovery/upload path. C4 uses these ids for runner
discovery; new scenarios append additively and bump nothing — ids are
immutable once published.
