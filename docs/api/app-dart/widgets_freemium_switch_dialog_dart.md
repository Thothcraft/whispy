# `freemium_switch_dialog.dart`

<small>`widgets/freemium_switch_dialog.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/widgets/freemium_switch_dialog.dart)</small>

## class `FreemiumSwitchHandler`

Handler for freemium transcription switching
Decides when to offer the plans sheet; the sheet itself goes through [PromptQueue].

### `_eligible(BuildContext context, CaptureProvider captureProvider)`

Whether the Plus meter warning applies right now.

### `checkAndShowPaywall(BuildContext context, CaptureProvider captureProvider)`

Call on every capture change. Offers the plans sheet once per session, only when the meter
actually crosses the threshold (not on every capture notification), and never over a recording:
the sheet is queued, and [PromptQueue] holds it until capture stops. Returns true when it was
queued.

### `freeCapEligible(UsageProvider usage)`

A free plan at this month's cloud cap that hasn't chosen the phone yet gets [showFreeCapSheet].

### `_offerFreeCap(BuildContext context)`

The free plan's at-cap sheet: Omi Pro first, this phone second. Returns true when it handled the
prompt (including deciding to show nothing), false to fall through to the plans sheet.

### `_offerOnDevice(BuildContext context)`

With the on-device flag on and this month's usage limit reached, offers transcribing on this phone before
the plans sheet. Returns true when it handled the prompt.

### `checkAndShowDialog(BuildContext context, CaptureProvider captureProvider)`

Legacy method name for backward compatibility

### `dispose()`

Clean up resources

### `resetSession()`

Reset for new session (call when recording starts)

### `resetDialogFlag()`

Reset just the dialog shown flag

## class `_PlansSheetWrapper extends StatefulWidget`

Wrapper widget to create animation controllers for PlansSheet

## class `_PlansSheetWrapperState extends State<_PlansSheetWrapper> with TickerProviderStateMixin`

### `initState()`

### `dispose()`

### `build(BuildContext context)`
