# `ResourceMonitor.swift`

<small>`ResourceMonitor.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ResourceMonitor.swift)</small>

## enum `MemoryPressureLevel : String, Equatable, Sendable`

## struct `MemoryPressureDecision : Equatable, Sendable`

## struct `MemoryPressureEpisodeTracker : Sendable`

Owns one memory-pressure episode independently from the sampling timer.

The old monitor used only a five-minute timestamp cooldown. A process that
remained above 800 MB consequently repeated the same alert every five
minutes forever, while a small dip around the threshold could start another
apparent episode. Hysteresis gives recovery one authoritative owner, and a
slower sustained reminder preserves visibility for pressure that never
clears without flooding triage.

## class `ResourceMonitor`

### `start()`

Start monitoring resources

### `stop()`

Stop monitoring resources

### `getCurrentResources()`

Get current resource snapshot

### `reportResourcesNow(context: String)`

Log current resources (call before known heavy operations and at termination).

## struct `ResourceSnapshot`

### `asDictionary()`
