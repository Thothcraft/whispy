# `held_audio_views.dart`

<small>`pages/held_audio/held_audio_views.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/held_audio/held_audio_views.dart)</small>

## class `HeldRecordingLockedRow extends StatelessWidget`

### `build(BuildContext context)`

## class `SaveLiveHoursRow extends StatelessWidget`

The one held-audio control left on Plan & Usage: a paid owner on a phone that can run the engine.

### `build(BuildContext context)`

## Functions

### `heldAudioPhoneEligible(OnDeviceTranscriptionController controller)`

Same eligibility as the on-device overflow offer: this phone can run the engine.

### `openHeldAudioPlans(BuildContext context)`

### `heldByFreeAllowance(ServerConversation conversation, UsageProvider? usage)`

A recording held by the free plan's monthly allowance: the server says its transcription wait ran
out with no failure receipt, and this free plan's cloud minutes are spent. A paid or unknown plan,
an unloaded subscription and an older server (no `transcription_wait`) all answer false and keep
the failed row with Try Again.

### `lockedHeldRecordings(HeldAudioSummary? held, ProcessingBacklog? backlog)`

Recordings still waiting for a plan or an allowance, as locked rows. A running release shows none.
