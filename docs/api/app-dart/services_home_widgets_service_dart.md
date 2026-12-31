# `home_widgets_service.dart`

<small>`services/home_widgets_service.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/home_widgets_service.dart)</small>

## class `HomeWidgetsService`

Writes the widget documents to the App Group through the battery widget's channel, only when
one changed, and asks iOS to redraw that widget. Nothing happens off iOS.

### `publish(String key, Map<String, Object?>? document)`

Publishes [document] under [key]; null clears it (the widget then asks to open Omi).

### `clear()`

Signing out: no tasks or conversation titles stay on the Home Screen.

## Functions

### `image(BtDevice device)`

The picture the widget shows for [device]: the product photo the app shows, from the widget's
assets. An Omi pendant is "device-omi", which the widget swaps for its lights-off photo while
disconnected, as the device page does.

### `latestOf(List<ServerConversation> conversations)`

The newest finished conversation that was kept (not discarded), or null when there is none.
