# `capture_phone_discard_policy.dart`

<small>`services/capture/capture_phone_discard_policy.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/capture_phone_discard_policy.dart)</small>

## class `PhoneDiscardRequested extends CaptureEvent`

Undo on Home's recording bar: end the phone's live recording and keep nothing of it. Ownership
moves exactly as for a user stop (a pendant the phone took over from resumes, the capture policy
returns to its value at start); only the teardown differs ([DiscardPhoneLiveStage]). Ignored
unless the phone owns a live (not Transcribe Later) recording.

## class `DiscardPhoneLiveStage extends CaptureStage`

Live phone teardown that keeps nothing: the buffered tail is not flushed, and the recording's
WAL audio and in-memory transcript are dropped ([PhoneDiscardRequested]).

## Functions

### `_reducePhoneDiscard(CaptureCoordinatorState state)`

A discard is a user stop whose live teardown keeps nothing. Batch recordings (Transcribe Later)
and captures the phone does not own are left alone.
