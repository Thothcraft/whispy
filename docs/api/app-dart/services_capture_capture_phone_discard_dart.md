# `capture_phone_discard.dart`

<small>`services/capture/capture_phone_discard.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/capture_phone_discard.dart)</small>

## class `_PhoneDiscardState`

Mutable state for [_CapturePhoneDiscard], in one controller field.

## extension `_CapturePhoneDiscard on CaptureController`

Undo on Home's recording bar: stop the phone's live recording and keep nothing of it. There is
no Home row, nothing is processed, and no audio is left for offline sync. If speech already
reached the server, its in-progress copy is deleted once the socket has closed. Its id is the
recording id the phone sent as `client_conversation_id`; a discard in the first seconds comes
before any silence rollover could mint another.

The server delete is an obligation that outlives the app run: it is persisted before the first
attempt and cleared only when the server accepts it, so a phone that is offline or killed before
then deletes it on a later launch, before the stale in-progress sweep could finalize it.

### `_discardPhoneRecording()`

### `_resumeDiscardDeletes()`

Launch: retry the deletes an earlier run could not finish, for the account signed in now.

### `_startDiscardDelete(_PendingDiscardDelete entry)`

### `_deleteDiscardedServerCopy(_PendingDiscardDelete entry)`

The delete answers 204, and records the tombstone, whether or not a row was ever created, so
only a transport or server failure retries. What this run cannot finish waits for the next.

### `_savePendingDeletes(List<_PendingDiscardDelete> entries)`

### `_discardPhoneLiveBody()`

[_stopPhoneLiveBody] without keeping anything. The buffered tail is not flushed to the WAL or
the socket, this recording's WAL audio is dropped, and the in-memory transcript is cleared, so
nothing on the phone can make it a conversation later.

## class `_PendingDiscardDelete`

One discarded recording whose server copy still has to be deleted, for the account that made it.

### `decode(String raw)`
