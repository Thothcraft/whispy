# `omi_map_preview.dart`

<small>`widgets/omi_map_preview.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/widgets/omi_map_preview.dart)</small>

## class `OmiMapPin`

A single map pin coordinate rendered by [OmiMapPreview].

## class `OmiMapPreview extends StatefulWidget`

The one map preview surface in the app: a static-map image in the app's
light or dark style, fetched from the backend proxy, falling back to a
deterministic canvas with pin dots while loading, offline, or whenever the
image cannot be rendered — it never shows an error state.

The preview is non-interactive by design; wrap it in a GestureDetector that
hands off to `MapsUtil.launchMap` (native map app) for interaction.

## class `_OmiMapPreviewState extends State<OmiMapPreview>`

### `initState()`

### `_resolveAuthHeader()`

### `build(BuildContext context)`

## class `_PinDotsCanvas extends StatelessWidget`

Deterministic, offline-safe map placeholder: a plain canvas with one dot per
pin in the theme's ink (white on dark, black on light, like the map's
markers), placed by normalizing the pins' bounding box into the available
box. Never looks broken; identical pins always paint identically.

### `build(BuildContext context)`

## class `_PinDotsPainter extends CustomPainter`

### `paint(Canvas canvas, Size size)`

### `_samePins(List<OmiMapPin> other)`

## Functions

### `normalizeOmiMapPins(List<OmiMapPin> pins)`

The pins the map shows for [pins]: quantized to four decimals to match the
server's cache quantization (~11m), which makes repeat renders of the same
place a cache hit for every user, without pins that quantize onto an
already-included one, and at most [kOmiMapPreviewMaxPins]. The URL and the
fallback canvas both use this set, so the canvas dots match the image's pins.
