# `PushToTalkManager+InputDeviceRouting.swift`

<small>`FloatingControlBar/PushToTalkManager+InputDeviceRouting.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/PushToTalkManager+InputDeviceRouting.swift)</small>

## struct `PTTAudioDeviceProbe : Sendable`

The CoreAudio reads PTT routing needs, behind a seam so a fault test can stall
the HAL without a genuinely wedged driver.

## enum `PTTInputDeviceRouting`

Resolves the PTT microphone policy without coupling the selection policy to
CoreAudio enumeration. An explicit user choice always wins; Automatic keeps
Bluetooth output on A2DP by preferring the built-in microphone.

CoreAudio property reads have no deadline and no cancellation: against a wedged
audio driver they block for as long as the driver stays wedged. PTT resolves its
input device on the main actor at turn start, so those reads must never happen
there — not even behind a bounded wait, which still freezes the run loop for the
whole budget. The HAL is therefore read only on `probeQueue`, and the main actor
reads the resulting snapshot under a lock.

## struct `Snapshot : Sendable, Equatable`

One completed HAL read. Carries the UID it was resolved for so a snapshot
taken before the user changed their microphone is never applied afterwards.

## enum `UnattendedWarmCaptureRoute : Equatable`

## extension `PushToTalkManager`

### `preferredPTTInputOverrideDeviceID()`

Non-blocking. Kicks the next HAL read and answers from the last one that landed.

### `unattendedWarmCaptureRoute()`

The device an unattended warm capture may open, or `.refused`. Non-blocking
like `preferredPTTInputOverrideDeviceID`, and it kicks the next HAL read the
same way — so a warm-up refused because routing has not resolved yet leaves
a snapshot behind for the trigger that follows, rather than refusing forever.

Deliberately not `preferredPTTInputOverrideDeviceID`: that answers "where
should this press capture from", and a press is consent. This answers the
stricter "may we hold a microphone open with nothing the user did behind
it", and a missing snapshot is a refusal rather than the system default.

### `warmPTTInputRouting()`

Warms the routing snapshot at the start of a turn, before the turn's own setup
work, so the HAL read overlaps that work instead of gating capture on it.

## Functions

### `snapshot(matching selectedUID: String)`

### `beginRefresh()`

### `finishRefresh(_ snapshot: PTTInputDeviceRouting.Snapshot)`

### `reset()`
