# `open_loops.dart`

<small>`backend/schema/open_loops.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/schema/open_loops.dart)</small>

## enum `OpenLoopAction`

The three answers a card accepts; mirrors the backend `CARD_ACTIONS`.

## extension `OpenLoopActionWire on OpenLoopAction`

## class `OpenLoopCard`

### `fromGenerated(wire.GeneratedOpenLoopCard generated)`

## class `OpenLoopCardsResponse`

### `fromGeneratedWireJson(Map<String, dynamic> json)`

The listing tolerates a card the writer never should have produced: every
row is decoded through the generated contract first, and rows that fail it
(or lose an identity field) are dropped, so one bad card cannot fail the
whole day's listing.

## class `OpenLoopAnswerResult`
