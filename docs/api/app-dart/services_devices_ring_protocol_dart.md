# `ring_protocol.dart`

<small>`services/devices/ring_protocol.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/devices/ring_protocol.dart)</small>

## class `RingProtocol`

Pure-data helpers for the ring-buffer storage protocol (firmware 3.0.20+,
omi PR #7216). Kept free of BLE/connection state so they can be unit-tested.

Wire shapes (all multi-byte fields BE on the wire unless noted otherwise;
only the 16-byte status read uses LE because that's what the firmware
emits on the read characteristic).

Status read (storage_read_control char, 16 bytes, u32 LE x4):
[used_bytes][unread_packets][free_bytes][rtc_valid]

Notifications on the control char (one opcode byte + payload):
0x01 ACK         [0x01][status]
0x02 INFO        [0x02][read:u64][write:u64][cap:u32][dropped:u64][pkt_size:u16]
0x03 DATA        [0x03][raw_bytes...]   <-- not aligned to record boundaries
0x04 DONE        [0x04][status][next_seq:u64]
0x05 READ_BEGIN  [0x05][transfer_start_seq:u64][packet_count:u32]

Each ring record (packet_size = 444 bytes):
[timestamp:4 BE][audio_payload:440]
The 440-byte payload is packed [size:1][frame:size]... with zero padding.

### `isRingBufferFirmware(String? version)`

### `parseStatus(List<int> value)`

Parse the 16-byte status read into a RingStatus. Returns null if the
payload is too short.

### `parseInfoNotification(List<int> value)`

Parse a NOTIFY_INFO (0x02) notification into a RingInfo. Returns null if
the leading opcode is wrong or the payload is truncated.

### `parseLiveMarkNotification(List<int> value)`

### `parseDoneNotification(List<int> value)`

Parse a NOTIFY_DONE (0x04) notification.
Returns null if the leading opcode is wrong or the payload is truncated.

### `parseReadBeginNotification(List<int> value)`

Parse a NOTIFY_READ_BEGIN (0x05) notification.

### `encodeAdvanceCommand(int newReadSeq)`

Encode CMD_RING_ADVANCE payload: [0x12][new_read_seq:u64 BE].

### `encodeCustodyEnableCommand(int requestedCaps)`

### `encodeAdvanceIdCommand(int ringId, int newReadSeq)`

### `readRecordTimestamp(List<int> record)`

Read the 4-byte big-endian timestamp prefix of a ring record as epoch seconds,
or 0 (no usable time) when the record carries the uptime flag.
Caller is responsible for supplying a buffer of at least 4 bytes.

### `parseAudioPayload(List<int> audio)`

Parse the 440-byte audio payload of a ring record into opus frames.
Format: [size:1][frame:size]... with zero padding allowed at any point.
A leading byte of 0 is a no-op padding marker; otherwise it is the
length of the next frame.

Boundary uses `>=` to match the firmware's overflow rule in
transport.c:write_to_storage — at the boundary the firmware writes a
trailing size byte without its frame (the frame goes to the next 440B
block); the bytes after it are stale and must not be parsed.

## class `LiveMarkNotification`

## class `DoneNotification`

Decoded NOTIFY_DONE payload.

## class `ReadBeginNotification`

Decoded NOTIFY_READ_BEGIN payload.

## class `RingRecordReassembler`

Reassembles unaligned NOTIFY_DATA byte chunks into 444-byte ring records.
Internal buffer holds bytes that don't yet form a full record. Call
[append] for each NOTIFY_DATA payload (with the 0x03 opcode already
stripped); call [drainRecords] to pull complete records.

### `append(List<int> bytes)`

### `drainRecords()`

Pop and return all complete 444-byte records currently buffered.
Leftover (incomplete) bytes remain in the buffer for the next append.
