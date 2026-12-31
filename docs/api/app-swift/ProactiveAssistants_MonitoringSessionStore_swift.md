# `MonitoringSessionStore.swift`

<small>`ProactiveAssistants/MonitoringSessionStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/MonitoringSessionStore.swift)</small>

## protocol `MonitoringSessionPersisting : AnyObject`

### `load()`

The one active session record, if any. Nil once cleared or if nothing
has ever been saved.

### `save(_ record: MonitoringSessionRecord)`

Overwrites the single stored record. Called on start and updated on
every heartbeat, pause, and resume.

### `clear()`

Removes the stored record. Called after a normal `stopMonitoring()`
finishes and emits its event, and after a recovered record has been
reported at next launch.

## class `MonitoringSessionDefaultsStore : MonitoringSessionPersisting`

### `load()`

### `save(_ record: MonitoringSessionRecord)`

### `clear()`
