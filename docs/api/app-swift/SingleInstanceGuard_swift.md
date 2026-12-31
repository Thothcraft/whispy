# `SingleInstanceGuard.swift`

<small>`SingleInstanceGuard.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/SingleInstanceGuard.swift)</small>

## enum `SingleInstanceGuard`

Prevents a second live copy of the app (same bundle id + launch mode) from
running concurrently against the same on-disk state.

Why this matters: two live instances share `~/Library/Application Support/Omi/`
(the Rewind SQLite DB and its `.omi_running` crash flag) and the `UserDefaults`
domain keyed by the bundle id. A second instance racing the first can corrupt the
database, clobber `lastSessionCleanExit` / auth state, and double-register global
shortcuts. LaunchServices usually coalesces a double-click into the running app,
but `open -n`, a launch from a second bundle path, a Sparkle relaunch race, or a
stale Dock item can each spawn a true duplicate — this guard is the backstop.

Mechanism: a per-`(bundle id, launch mode)` advisory `flock`. The OS releases the
lock automatically when the process dies, so a crashed instance never leaves a
stale lock behind (unlike a PID file). Keying on the bundle id keeps parallel
*named* dev/test bundles (`com.omi.omi-*`, `com.omi.desktop-dev`) independent of
each other and of production — and lets the separately-identified Omi Beta app
(`com.omi.computer-macos.beta`, isolated "Omi Beta" storage root) run beside
stable while still refusing a true duplicate of itself. Keying on the launch mode keeps rewind-only mode
(`--mode=rewind`) and the full app — which the rewind window intentionally spawns
via `open -n` — from evicting one another.

## enum `LockResult : Equatable`

Result of attempting to take the single-instance lock.
