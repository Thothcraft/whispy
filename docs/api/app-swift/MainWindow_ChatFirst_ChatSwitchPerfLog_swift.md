# `ChatSwitchPerfLog.swift`

<small>`MainWindow/ChatFirst/ChatSwitchPerfLog.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/ChatFirst/ChatSwitchPerfLog.swift)</small>

## enum `ChatSwitchPerfLog`

Opt-in, in-app telemetry for the route switch into Chat.

A reader's "navigating to Chat feels slow" complaint cannot be answered from
the automation bridge's `navigate` round trip — that number includes the
bridge's own poll loop. This logger stamps the real in-app spans instead:
route-select entry, destination teardown, QueryShellHome construction,
transcript appearance, first laid-out document, the settled initial restore,
and the composer's caret claim. Every mark is printed as one
`SWITCH_PERF` line to stdout (the dev bundle redirects it to the app log),
each carrying milliseconds elapsed since that switch's `switchBegin`.

A switch also runs a main-thread stall watchdog: a background queue pings
the main queue every 5 ms until the switch ends and reports every gap over
40 ms, so the span where the window cannot process input is measured
directly rather than inferred.

Disabled unless `OMI_SWITCH_PERF` is set in the environment, in which case
every call returns after one nil-check. It changes no behaviour; it only
prints.

## Functions

### `start()`

### `stopAndReportWorstStall()`

Cancels the pinger and returns the worst observed main-queue hop lag.
