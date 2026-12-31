# `AppStartupTiming.swift`

<small>`Observability/AppStartupTiming.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Observability/AppStartupTiming.swift)</small>

## enum `AppStartupTiming`

Wall-clock start of this process, read from the kernel process table.

`App Startup Timing` reported `time_to_interactive_ms` values of 11–131ms,
which is not a cold start of a SwiftUI app — it was the duration of
`ViewModelContainer.loadAllData()`, which begins long after `main()`. The
only honest source for "when did this process actually start" is
`kinfo_proc.kp_proc.p_starttime`, which the kernel stamps at exec, before
dyld, before `main`, and before any code of ours could take a timestamp.
