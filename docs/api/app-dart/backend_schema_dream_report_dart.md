# `dream_report.dart`

<small>`backend/schema/dream_report.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/schema/dream_report.dart)</small>

## enum `DreamRunStatus`

## class `DreamEdit`

What the agent proposed for one record. In shadow mode [outcome] is `shadow`: nothing changed.

## class `DreamTerm`

## class `DreamFeedback`

## class `DreamRun`

### `fromJson(Map<String, dynamic> json)`

Isolate malformed history rows without bypassing the backend-owned wire decoder.

### `fromGenerated(wire.GeneratedDreamRun value)`

## class `DreamReport`

### `fromJson(Map<String, dynamic> json)`

## enum `DreamRunNowRefusal`

Why a run-now request did not produce a run.

## Functions

### `_status(String value) => switch (value)`
