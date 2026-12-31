# `app_snackbar.dart`

<small>`utils/alerts/app_snackbar.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/alerts/app_snackbar.dart)</small>

## class `AppSnackbar`

Legacy context-free adapter over [OmiFeedback], for providers and services that only have the
global navigator. Code with a `BuildContext` calls `OmiFeedback` directly.

Timings follow [OmiFeedbackTiming]; the old per-call `color` and `duration` arguments are
accepted for source compatibility and ignored, so every toast looks and lasts the same.
