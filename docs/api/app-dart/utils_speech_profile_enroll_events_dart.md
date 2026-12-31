# `speech_profile_enroll_events.dart`

<small>`utils/speech_profile_enroll_events.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/speech_profile_enroll_events.dart)</small>

## enum `SpeechProfileEnrollEvent`

Honest speech-profile enroll telemetry (#12765).

`Onboarding Step Speech Profile Completed` used to fire on All Done even
when the upload failed or the user skipped. These events are the ones
that mean a voiceprint actually did or did not land.

## Functions

### `speechProfileEnrollEventName(SpeechProfileEnrollEvent event)`
