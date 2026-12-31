# `ProactiveCaptureSystemProbe.swift`

<small>`ProactiveAssistants/Core/ProactiveCaptureSystemProbe.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Core/ProactiveCaptureSystemProbe.swift)</small>

## struct `ProactiveCaptureSystemProbe : Sendable`

The window-server state the 1 Hz capture tick gates on, read **off** the main actor.

Every read behind this type is a synchronous round trip to the WindowServer, and the capture
poll takes them once a second for the life of the process. Measured on a 74-window desktop
(`sample <pid> 20 1`, app idle): `CGWindowListCopyWindowInfo` cost ~1.9 ms per call and the tick
made two of them, so the two gates together held the main thread for ~7 ms out of every second —
141 of the 199 non-idle main-thread samples in a 20 s trace. That is longer than a 120 Hz frame,
once a second, forever: a dropped frame every second in any animation or scroll.

None of it needs the main actor. It is process-wide system state, the C APIs are thread-safe,
and the tick is already `async`, so the reads happen on a background executor and only the two
decisions come back. The main-actor reads that remain at the call site (`NSWorkspace`) are
main-thread API and measured at 0.000 ms.

## enum `ProactiveSpecialSystemMode : Sendable, Equatable`

Why capture is being skipped this tick. A value rather than a `Bool` so the reason survives the
hop back to the main actor and is still what gets logged.

## enum `ProactiveCaptureSystemProbeReader`
