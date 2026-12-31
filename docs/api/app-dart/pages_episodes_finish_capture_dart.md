# `finish_capture.dart`

<small>`pages/episodes/finish_capture.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/episodes/finish_capture.dart)</small>

## enum `FinishEntry`

Where Finish was tapped.

## Functions

### `finishedPageFor(FinishOutcome outcome) => switch (outcome)`

The page a successful Finish opens, or null when the outcome opens nothing.

### `finishMessage(BuildContext context, FinishOutcome outcome)`

The sentence that tells the reader what Finish did when it opens nothing.

### `retryFinishFromHome(BuildContext context, CaptureProvider provider)`

Try Again for a Finish that failed on Home: send it again and show its outcome there.
