# `transcript_rows_viewport.dart`

<small>`widgets/transcript_rows_viewport.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/widgets/transcript_rows_viewport.dart)</small>

## class `_SegmentHighlight extends StatefulWidget`

Rebuilds one transcript line only when that line gains or loses the playhead
highlight. A reader fling moves the highlight often; rebuilding the list for
each move lays out every visible line again.

## class `_SegmentHighlightState extends State<_SegmentHighlight>`

### `initState()`

### `didUpdateWidget(_SegmentHighlight oldWidget)`

### `dispose()`

### `_subscribe(ValueListenable<String?>? highlighted)`

### `_unsubscribe()`

### `_onHighlight()`

### `setState(()`

## class `_LiveTranscriptScrollView extends CustomScrollView`

### `buildViewport(BuildContext context, ViewportOffset offset, AxisDirection axisDirection, List<Widget> slivers)`

## class `_LiveTranscriptViewport extends Viewport`

### `updateRenderObject(BuildContext context, RenderViewport renderObject)`

## class `_LiveTranscriptRenderViewport extends RenderViewport`

### `performLayout()`
