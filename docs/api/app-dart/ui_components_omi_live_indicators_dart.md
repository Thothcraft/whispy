# `omi_live_indicators.dart`

<small>`ui/components/omi_live_indicators.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/ui/components/omi_live_indicators.dart)</small>

## class `CaptureStateAnnouncement extends StatefulWidget`

Announces [message] to the screen reader when it changes, instead of marking the whole
[child] subtree `liveRegion: true`. A live region re-announces on every semantics change, so
wrapping a per-second elapsed-time label in one re-announces the whole row every tick. Here
[message] carries only the capture-state transition (e.g. "Live" to "Paused"), not the ticking
elapsed text, so it only fires on a real state change; [child] keeps its own default semantics
so the current elapsed time still reads out when a screen reader user navigates to it.

## class `_CaptureStateAnnouncementState extends State<CaptureStateAnnouncement>`

### `didUpdateWidget(CaptureStateAnnouncement oldWidget)`

## class `OmiActivityRing extends StatefulWidget`

A thin arc that circles [child] while background work runs (offline sync, processing). Quiet
by design: no text, no colour, just motion around a glyph that already has a label. The arc
turns on a faint full track, so every frame reads as a ring. Under Reduce Motion it is still.

## class `_OmiActivityRingState extends State<OmiActivityRing> with SingleTickerProviderStateMixin`

### `didChangeDependencies()`

### `didUpdateWidget(OmiActivityRing oldWidget)`

### `_sync()`

### `dispose()`

### `build(BuildContext context)`

## class `_ArcPainter extends CustomPainter`

### `paint(Canvas canvas, Size size)`

## class `OmiLiveDot extends StatefulWidget`

The live dot: green, gently pulsing while [live]; grey and still otherwise (paused, waiting).
Green is reserved for live and listening. Still under Reduce Motion.

## class `_OmiLiveDotState extends State<OmiLiveDot> with SingleTickerProviderStateMixin`

### `dispose()`

### `build(BuildContext context)`

## class `OmiBreathingDot extends StatefulWidget`

A small live dot with one thin ring breathing out of it, every 2.4 s. The quiet live mark for
rows that sit among ordinary ones (Home's live episode): the primary text colour, no green
(David 2026-10-23). Grey and still when not [live], and still under Reduce Motion.

## class `_OmiBreathingDotState extends State<OmiBreathingDot> with SingleTickerProviderStateMixin`

### `dispose()`

### `build(BuildContext context)`

## class `_BreathingRingPainter extends CustomPainter`

The ring changes only its paint, not widget size/layout or opacity layers.

### `paint(Canvas canvas, Size size)`
