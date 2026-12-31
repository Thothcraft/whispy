# `CallAppAudioDailyLedger.swift`

<small>`Audio/CallAppAudioDailyLedger.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Audio/CallAppAudioDailyLedger.swift)</small>

## struct `CallAppAudioDailyLedger`

Persists the current local day's call-audio aggregates and flushes the
previous day. Sparkle relaunches the app about hourly, so the counters live
in UserDefaults rather than only in the detector.

### `nativeCallIdentity(bundleID: String)`
