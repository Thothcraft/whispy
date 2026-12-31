# `LaunchAtLoginPreference.swift`

<small>`Preferences/LaunchAtLoginPreference.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Preferences/LaunchAtLoginPreference.swift)</small>

## enum `LaunchAtLoginPreference`

The policy half of launch-at-login: who decided, and what the default is.

`LaunchAtLoginManager` owns the system call; this type owns the user's
recorded intent and the one-shot default-on migration decision, so both are
testable without `SMAppService`. Rule: Omi launches at login unless the user
turned it off in Settings. A fresh install starts on; an existing install is
re-evaluated exactly once (V2) and enabled unless the decline marker exists.

## struct `MigrationDecision : Equatable`
