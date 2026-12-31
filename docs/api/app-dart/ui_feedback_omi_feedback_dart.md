# `omi_feedback.dart`

<small>`ui/feedback/omi_feedback.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/ui/feedback/omi_feedback.dart)</small>

## enum `OmiFeedbackKind`

### `claimBottomClearance(double Function(BuildContext context) clearance)`

Sets [bottomClearance] for a root screen, from `initState`; call the release from `dispose`.
The release clears only its own clearance, because the next root screen mounts before the old
one is disposed (Home is replaced by sign-in when a session expires).

### `ownInfoFeedback()`

A guided surface renders explanatory notices itself. The release is
idempotent so disposing that surface always restores normal info feedback.

### `info(BuildContext context, String message)`

Tells the reader something they did not directly cause. 4 s.

### `_extraBottom(BuildContext context)`

### `_icon(OmiFeedbackKind kind, IconData? icon)`

## class `OmiFeedbackClearance extends InheritedWidget`

Lifts toasts shown from inside [child] by [bottom] points, clear of a pinned bottom action the
page draws over its content (the conversation page's Ask Omi bar). Takes precedence over
[OmiFeedback.bottomClearance] for those toasts. A sheet shown from the page is not inside it; pass
the page's context to [OmiFeedback] when such a toast lands on the page.
