# `capture_session_owner.dart`

<small>`services/capture/capture_session_owner.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/capture_session_owner.dart)</small>

## class `CaptureSessionToken`

## class `_InFlightConnect`

## class `_PublishedConnect`

## class `CaptureSessionOwner implements CaptureRecoveryRequests`

Extracted ownership boundary; implementation belongs to App core/C1.
No constructor below resolves a singleton or starts work.

### `replaceSession(String identity)`

### `setForegroundRequired(bool required)`

Latest desired hold wins. A stop admitted while start is pending waits,
then stops once; a failed start stays not-running and may retry.
FGS publication is the settled running flag, not session identity: a
replaceSession must not drop an admitted hold, but close() must.

### `_runForeground()`

### `_preferTrigger(WakeTrigger? existing, WakeTrigger incoming)`

### `_runRecovery(CaptureSessionToken admitted)`

### `wakeIfCurrent(CaptureSessionToken token, WakeTrigger trigger)`

Generation-guarded coordinator wake. [requestRecovery] is the coalesced
caller-facing admit; this helper skips a wake whose session already rolled.

### `close()`

Invalidates synchronously, then drains owned teardown. Idempotent.

### `_drainClose()`
