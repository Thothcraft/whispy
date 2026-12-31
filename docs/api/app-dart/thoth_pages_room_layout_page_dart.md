# `room_layout_page.dart`

<small>`thoth/pages/room_layout_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/thoth/pages/room_layout_page.dart)</small>

## class `RoomLayoutPage extends StatefulWidget`

## class `_RoomLayoutPageState extends State<RoomLayoutPage>`

### `initState()`

### `_load()`

### `_tick(RoomProvider room)`

### `dispose()`

### `_save()`

### `setState(()`

### `_renameZone(String id)`

### `build(BuildContext context)`

## class `_LivePresence extends StatelessWidget`

### `build(BuildContext context)`

## class `_RoomPlan extends StatelessWidget`

Interactive floor plan: the room outline with its 3×2 zones (FAR on
top, NEAR at the front wall) and a draggable Room1 marker that snaps
to the nearest wall. Tap a cell to rename; the live zone glows.

### `_handleDrag(Offset local, Size size)`

### `build(BuildContext context)`

### `cell(String id)`

## class `_RadarCompass extends StatelessWidget`

Compass view from Room1's wall: three radar sectors (L/M/R) as a
fan — each slice fills by live SNR relative to its threshold, the
occupied direction lights up, values labelled in dB.

### `build(BuildContext context)`

## Functions

### `zoneDefaultName(String id)`

### `_modelLabel(String id) => switch (id)`
