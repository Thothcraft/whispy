# `StallDetector.swift`

<small>`Chat/StallDetector.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/StallDetector.swift)</small>

## actor `StallDetector`

Tracks whether the active chat turn is making forward progress and
surfaces transitions to `.slow` / `.stalled` so the UI can render
progress affordances and a Cancel banner.

Two timers track independently:
- **Inter-event gap** — ms since the last event of any kind.
Captures "the bridge stopped streaming."
- **Per-tool no-progress gap** — ms since each in-flight tool last
reported progress. Captures "this specific tool stopped moving."

The detector is pure logic: time is passed in as a parameter on
every operation, so tests can drive it instantly without wall-clock
waits and production wraps it in a periodic `tick(atMs:)` task.

Wiring:
- On every bridge callback, `ChatProvider` calls
`await detector.step(kind: .other, atMs: now)` (or
`.toolStarted(id:)` / `.toolCompleted(id:)` for tool events).
- A background task running while the turn is active calls
`await detector.tick(atMs: now)` every ~500ms so promotions
surface even when no new events arrive.
- Returned transitions drive `ToolCallStatus` updates and the
message-level Cancel banner.

### `currentToolState(id: String)`

Current promoted state for a specific tool, or `.running` if the
tool isn't currently tracked (either never started or already
completed).

### `snapshotToolStates()`

Snapshot of all in-flight tool states. Useful for the UI's "any
tool stalled?" check that gates the message-level banner.

### `toolIdsWithoutProgress(durationMs: Int, atMs: Int)`

IDs of tools that have gone too long without a progress update. The caller
owns the recovery action (for example, interrupting the bridge); the
detector remains pure and does not perform side effects itself.

### `isSilentWithoutActiveTools(durationMs: Int, atMs: Int)`

A generic bridge timeout may fire only after a full quiet interval with
no tool in flight. Active tools have their own no-progress watchdog.

### `step(kind: EventKind, atMs: Int)`

Record an event at simulated time `atMs` and return any state
transitions caused by both the observation itself (e.g. a new
event arriving while the detector was `.stalled` flips it back to
`.running`) and by elapsed time up to `atMs`.

`step` is the entry point production wiring uses on every bridge
callback. Tests may use `step` and `tick` interchangeably; `step`
= observe + tick in a single actor hop.

### `tick(atMs: Int)`

Advance to `atMs` without recording a new event. Returns any
transitions caused by elapsed time crossing a threshold. Idempotent
— calling `tick` repeatedly with the same `atMs` returns each
transition exactly once (subsequent calls with the same `atMs`
return an empty array).

Production wraps this in a periodic background task while a turn
is active so promotions surface even when no new events arrive.

## enum `State : Equatable, Sendable`

## enum `EventKind : Equatable, Sendable`

What kind of event observation is being recorded.

## enum `Transition : Equatable, Sendable`

A state change emitted by `step` or `tick`. Consumers translate
these into `ToolCallStatus` updates and banner state.
