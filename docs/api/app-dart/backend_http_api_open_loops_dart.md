# `open_loops.dart`

<small>`backend/http/api/open_loops.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/open_loops.dart)</small>

## Functions

### `_object(String body)`

The open-loop cards in Review ("Questions for you"). Every call returns a
typed [ApiResult]. An empty list means the day's cards are gone or the
feature is off — the Review page then looks exactly as it does without it.

A 409 from the answer call means the card was already answered elsewhere
(for example on another device); it stays answered.
