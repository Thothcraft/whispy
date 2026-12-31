# `wal_frame_encoder.dart`

<small>`services/wals/wal_frame_encoder.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/wal_frame_encoder.dart)</small>

## Functions

### `encodeWalFrames(List<List<int>> frames)`

The existing WAL layout: one little-endian uint32 length followed by the
payload for each frame. Allocate the output once, without per-frame headers,
byte buffers, or a growable List<int> holding every output byte as an int.

### `encodeLegacyWalFrames(List<List<int>> frames)`

Unchanged serializer for non-pendant WALs. Keeping this path separate leaves
phone and batch allocation behavior intact while optimizing the live pendant.
