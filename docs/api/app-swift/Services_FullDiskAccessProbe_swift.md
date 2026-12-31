# `FullDiskAccessProbe.swift`

<small>`Services/FullDiskAccessProbe.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/FullDiskAccessProbe.swift)</small>

## enum `FullDiskAccessProbe`

Distinguishes "Full Disk Access was never granted" from "it was granted, but
this process started before the grant".

macOS binds Full Disk Access at process start. A user who grants it while Omi
is running stays locked out until Omi relaunches, and an in-process read
fails exactly as it would if they had never granted anything. Telling those
two apart is the difference between "open System Settings" — which the user
has already done, and will do again to no effect — and "quit and reopen Omi".

The test is to ask a *child* process the same question. A freshly spawned
child inherits the current grant rather than the one in force when Omi
launched, so child-can-read plus parent-cannot means the grant is live and
only the restart is missing.

## enum `State : String, Sendable`
