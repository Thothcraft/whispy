# `empty_recording_notice.dart`

<small>`services/capture/empty_recording_notice.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/empty_recording_notice.dart)</small>

## enum `RecordingSurface`

Capture surface for `Recording Produced No Conversation`.

Phone mic is [phone]. Pendant and other hardware that is not an Apple Watch
is [omi]. The watch app is [watch].

## enum `EmptyRecordingReason`

## enum `ProcessAbsence`

Why POST /v1/conversations did not return a conversation row.

## class `InProgressProcessOutcome`

## class `RecordingCompletionFacts`

## enum `HomeEmptyExplanation`

What Home should say when the visible list is empty because a recording
never became a conversation the user can open.

## enum `DiscardedOnlyClaim`

First announcement, a later capture of the same discarded-only list, or
a list that is not discarded-only.

## Functions

### `recordingSurfaceForTelemetry(String? raw)`

Telemetry sources are `phone_mic_*` and `pendant_*`. Watch is not one of
those strings; [recordingSurfaceForSession] reads it from the device.

### `recordingSurfaceForConversation(ConversationSource? source)`

### `onlyDiscardedConversations(Iterable<bool> discardedFlags)`

True when every known conversation was discarded, so Home would otherwise
show the new-user empty state.
