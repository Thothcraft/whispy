# `ring_drain_policy.dart`

<small>`services/wals/ring_drain_policy.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/ring_drain_policy.dart)</small>

## Functions

### `decodeCustodyRingAudio(List<int> payload)`

Decode every complete packed frame before stamping a durable ring range.
Zero bytes are padding. A nonzero overrun cannot become an empty-record
proof or authorize reclaim of samples that were never written to the WAL.
