# `UpdateInstallActivity.swift`

<small>`Updater/UpdateInstallActivity.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Updater/UpdateInstallActivity.swift)</small>

## enum `UpdateInstallActivity`

Capture activity that makes an update relaunch destructive.

A Sparkle relaunch ends the live capture session: the relaunched app recovers it as
`crash_recovery` and opens a new one, so one call becomes two conversations. The updater
reads this gate instead of a VAD probe; the VAD gate it used to read has not been
instantiated since 2026-04, which made every deferral check a silent no-op.

Writers are the live capture paths (main actor); the reader is the Sparkle delegate and its
deferred-install timer, so state is guarded by a lock rather than actor isolation.
