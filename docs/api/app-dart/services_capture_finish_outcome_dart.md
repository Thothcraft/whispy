# `finish_outcome.dart`

<small>`services/capture/finish_outcome.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/finish_outcome.dart)</small>

## class `FinishOpened extends FinishOutcome`

The server made the conversation: open it.

## class `FinishProcessing extends FinishOutcome`

The server admitted the recording; its conversation is being made. Open the processing page.

## class `FinishNothingNew extends FinishOutcome`

Nothing new since the last Finish (or the server had already saved it: [alreadySaved]).

## class `FinishDiscarded extends FinishOutcome`

The server kept nothing: the recording was too short or had no speech.

## class `FinishNotReceived extends FinishOutcome`

The page showed words, but the server has none of them yet (a pendant's audio still on its way).
The recording carries on and is processed when the audio arrives.

## class `FinishSavedForLater extends FinishOutcome`

A phone Transcribe Later recording: it was saved on the phone and uploads on its own; its row on
Home is where it lives until then.

## enum `FinishFailure`

## class `FinishFailed extends FinishOutcome`

Nothing was processed. The caller keeps what the reader made on screen and offers Try Again,
which sends it again.

## class `FinishMadeNoRequest extends StateError`

Thrown by `finishCaptureWithOutcome` when the finish made no Process Now request: a phone
Transcribe Later recording, which is saved on the phone and uploads on its own.
