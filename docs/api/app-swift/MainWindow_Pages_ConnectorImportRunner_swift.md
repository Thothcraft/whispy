# `ConnectorImportRunner.swift`

<small>`MainWindow/Pages/ConnectorImportRunner.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/ConnectorImportRunner.swift)</small>

## class `ConnectorImportRunner : ObservableObject`

### `isRunning(_ connectorID: String)`

### `acknowledgeSuccess(connectorID: String)`

Clears a succeeded run's retained state once the user has seen it —
call when a sheet that displayed the success is dismissed. Failed runs
are deliberately kept until the next start so an error that lands
while the sheet is closed still surfaces on reopen.

## enum `Phase : Equatable`

## struct `RunState : Equatable`

## struct `RunMetrics : Equatable`

Bounded, privacy-safe metrics threaded from a connector operation to the
terminal telemetry emit. Only closed dimensions — never the operation's
user-facing `message` (that stays in `RunState` for the UI). See
``IntegrationConnectTelemetry`` for the contract.

## enum `RunOutcome`

## struct `ProgressSink`

Live progress reporting handed to a run's operation. Updates are
dropped once the run they were issued for is no longer the current
run, so a sink leaked past completion cannot corrupt a newer run.

### `update(title: String, detail: String)`
