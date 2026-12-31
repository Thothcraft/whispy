# `heard_today.dart`

<small>`pages/settings/device/heard_today.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/device/heard_today.dart)</small>

## Functions

### `_mergedSeconds(List<(double, double)> intervals, double windowStartSeconds, double windowEndSeconds)`

The union of [intervals] clipped to [windowStartSeconds, windowEndSeconds]:
overlapping speech is counted once, never once per row that names it.
