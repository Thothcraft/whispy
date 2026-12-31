# `product_telemetry.dart`

<small>`utils/analytics/product_telemetry.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/analytics/product_telemetry.dart)</small>

## enum `ProductJourney`

## enum `ProductSurface`

## enum `ProductOutcome`

## enum `ProductFailure`

## enum `ProductValue`

## class `ProductTelemetry`

The application-facing typed boundary. Generated events own exact wire shapes;
this object owns attempt lifetime, deduplication and identity fencing.

### `_send(RegisteredEvent event)`

## class `ProductAttempt`

### `bindObject(RecordReference? objectId)`

Bind the returned record only after its owner has supplied the real key.

### `firstResult()`

Call from a visible result/render boundary, not a transport callback alone.
