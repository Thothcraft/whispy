# `live_preview_engine.dart`

<small>`services/live_preview/live_preview_engine.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/live_preview/live_preview_engine.dart)</small>

## enum `LivePreviewEngineKind`

On-device engine that produced a session's live preview. Closed set; the
wire names are the telemetry and native channel values.

## enum `LivePreviewReason`

Why a session has (or does not have) an on-device preview. Closed set.

## class `LivePreviewStart`

The engine chosen for one session. [engine] is [LivePreviewEngineKind.none]
whenever [reason] is not [LivePreviewReason.ok].

## class `LivePreviewSpan`

One independently timed recognizer span (a word when the engine provides it).

## class `LivePreviewResult`

One recognizer hypothesis. A volatile result is replaced by the next result
with the same [segmentId]; a final one is settled.

### `fromWire(Object? value)`

## class `LivePreviewRuntimeFailure implements Exception`

A running engine stopped working for good (closed reason: engine_error).
Delivered as an error on [LivePreviewEngine.results].

## class `MethodChannelLivePreviewEngine implements LivePreviewEngine`

Native per-platform engine (iOS `LivePreviewPlugin.swift`). Deliberately a
separate channel from the single-flight `com.omi/on_device` overflow plugin.

### `stop()`
