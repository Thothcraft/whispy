# `rage_click_context_tracker.dart`

<small>`utils/analytics/rage_click_context_tracker.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/analytics/rage_click_context_tracker.dart)</small>

## class `RageClickContextTracker extends StatelessWidget`

Adds Flutter screen and control context to native iOS rage-click events.

PostHog's iOS detector sees Flutter as one `FlutterView`, so its native
element hierarchy cannot name the Dart widget that was tapped. This widget
resolves each pointer against the render objects under it and registers the
result as PostHog super properties. A rage click is detected on the third
nearby tap, so the matching context from the earlier taps is already native.

It reads the semantics annotations already present in the render tree
instead of holding a `SemanticsHandle`: a held handle makes every frame of
the app compile the semantics tree (about 15% of UI-thread frame work while
scrolling a list, measured in `test/perf/rage_click_semantics_cost_test.dart`).

### `_onPointerDown(PointerDownEvent event)`

### `build(BuildContext context)`

## class `RageClickContext`

## Functions

### `_findRouteName(RenderObject scope)`

The label of the route's title (the app bar marks it with `namesRoute`).

### `visit(RenderObject node)`

### `_findTarget(List<RenderObject> path)`

### `_textBelow(RenderObject root)`

Up to a few visible text runs inside a button or title, never a whole subtree.

### `_normalize(String value)`
