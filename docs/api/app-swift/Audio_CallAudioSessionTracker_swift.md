# `CallAudioSessionTracker.swift`

<small>`Audio/CallAudioSessionTracker.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Audio/CallAudioSessionTracker.swift)</small>

## struct `CallAudioBundleCounters : Codable, Equatable, Sendable`

Per-bundle microphone counters for one local day. Counts and duration
buckets only — no pids, device names, or window titles.

## struct `CallAudioSessionTracker`

Classifies microphone releases and two-way sessions from timestamped snapshots.

A bundle is "running input" when any of its processes is. `deviceSwitch`
(default input device changed within ±2s of the stop) wins over `callEnd`
(output already stopped, or stops within 1s) and `muteLike` (output keeps
running for at least 2s). Classification waits out that 2s window so a late
device change is not counted as a call end. Reacquire gaps longer than 300s
are dropped. A call-like session is two-way audio lasting at least 60s.

### `nativeCallIdentity(bundleID: String)`

`app:<bundle>#<n>` when the catalog says a mic release ends the call.
`n` starts at 1 and increments each time that app re-acquires input after
a release. Every other bundle keeps `app:<bundle>`.
