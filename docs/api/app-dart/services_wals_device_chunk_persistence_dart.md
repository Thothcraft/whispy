# `device_chunk_persistence.dart`

<small>`services/wals/device_chunk_persistence.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/device_chunk_persistence.dart)</small>

## extension `DeviceChunkPersistence on LocalWalSync`

All device drains use this transaction: admission, identical length-prefixed
bytes, flushed file, indexed WAL, then proof of durability before device ACK.
Naming callbacks preserve the producer's existing collision sequence.
New default collision names keep the capture timestamp as the last token,
which is the server's filename wire contract. Existing files are untouched.
