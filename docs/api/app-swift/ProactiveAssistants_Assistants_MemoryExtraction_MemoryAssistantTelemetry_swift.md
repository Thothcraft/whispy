# `MemoryAssistantTelemetry.swift`

<small>`ProactiveAssistants/Assistants/MemoryExtraction/MemoryAssistantTelemetry.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/MemoryExtraction/MemoryAssistantTelemetry.swift)</small>

## enum `MemoryAssistantTelemetry`

Closed, privacy-safe telemetry contract for the proactive macOS
`MemoryAssistant` (the screen-context extraction feature).

This mirrors the `ChatQueryTelemetryEvent` allowlist pattern: payloads are
pure value builders carrying only bounded dimensions. They never include
screen pixels, OCR text, window/app names, memory content, prompts, Gemini
responses, raw errors, or raw model material. Confidence is retained only as
a coarse bucket.

Two events live here, both distinct from the existing `Memory Extracted`
success terminal and from the recording-reconciliation `Memory Created` event
(which is a conversation/recording-session proxy, not an extracted memory):

- `Memory Assistant Setting Changed` — emitted on a user-initiated persisted
change to the two assistant settings that gate analysis, so the true
activation denominator (monitoring users who also enabled memory
notifications) becomes measurable.

- `Memory Assistant Analysis Run` — emitted once per *actual* Gemini
analysis attempt (not per captured frame and not on disabled/gated paths),
with a closed terminal `outcome`. It makes the analysis→extraction funnel
observable instead of exposing only the success terminal.

## enum `Setting : String, CaseIterable`

The two MemoryAssistant settings that gate analysis. Closed set.

## enum `AnalysisOutcome : String, CaseIterable`

Terminal outcome of one actual analysis attempt. Closed set — every
reachable analysis terminal maps to exactly one case. Do not invent cases
that cannot occur.

## struct `MemoryAssistantDurabilityRequest : Sendable`

Data needed by the real local-insert → backend-create → synced-receipt path.
It contains product data only while in-process; the telemetry emitted by the
pipeline below remains the closed, bounded schema in ``MemoryAssistantTelemetry``.

## protocol `MemoryAssistantDurabilityRunning : Sendable`

Injectable production boundary for a proactive memory extraction after the
model has produced a candidate. The actor owns the real SQLite/API operations;
tests inject a deterministic runner into the same pipeline used by
``MemoryAssistant`` rather than exercising a parallel helper.

### `persistAndSync(_ request: MemoryAssistantDurabilityRequest)`

## protocol `MemoryAssistantDurabilityOperating : Sendable`

The three production operations behind the durable sequence. Returning only
bounded receipts lets the sequence itself be exercised with deterministic
failures while the live implementation continues to own all product data.

### `insertLocalMemory(_ request: MemoryAssistantDurabilityRequest)`

### `createRemoteMemory(_ request: MemoryAssistantDurabilityRequest)`

## struct `MemoryAssistantRemoteReceipt : @unchecked Sendable`

Immutable handoff from backend creation to local sync-state persistence.
`ServerMemory` is an immutable decoded value whose members are value types;
the unchecked wrapper keeps that product payload inside the live operations
actor and never exposes it to telemetry or test payloads.

## enum `MemoryAssistantDurability`

## enum `Outcome : String, Equatable`

## actor `MemoryAssistantProductionDurability : MemoryAssistantDurabilityRunning`

Production sequence used by `MemoryAssistant`. Tests inject failures into
its operation boundary, so local insert, backend sync, and sync-receipt
classification are covered through the same runner that ships.

### `persistAndSync(_ request: MemoryAssistantDurabilityRequest)`

## actor `MemoryAssistantLiveDurabilityOperations : MemoryAssistantDurabilityOperating`

Live SQLite/API implementation. Owner checks stay adjacent to every product
mutation; tests replace this actor without adding mutable global hooks.

### `insertLocalMemory(_ request: MemoryAssistantDurabilityRequest)`

### `createRemoteMemory(_ request: MemoryAssistantDurabilityRequest)`

## actor `MemoryAssistantDurabilityPipeline`

The one path used by `MemoryAssistant` after a candidate passes confidence
filtering. Keeping the runner injectable makes all four durability terminals
behaviorally testable while preserving the real production wiring.
