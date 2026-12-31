# `lag_work_registry.dart`

<small>`utils/analytics/lag_work_registry.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/analytics/lag_work_registry.dart)</small>

## enum `LagWork`

Code-owned labels only; never put recording IDs, paths or user content here.

## class `LagWorkRegistry`

Bounded integer tokens and preallocated slots. Begin/end do no list/map
construction. Only a stall snapshot allocates. Completed spans are retained
because the watchdog may run just after the blocking work has returned.

### `begin(LagWork tag)`

### `end(int token)`

### `overlapping(int startUs, int endUs)`
