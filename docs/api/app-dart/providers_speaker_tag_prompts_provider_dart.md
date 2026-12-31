# `speaker_tag_prompts_provider.dart`

<small>`providers/speaker_tag_prompts_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/speaker_tag_prompts_provider.dart)</small>

## enum `SpeakerTagAnswer`

Answers the card can send. Wire values match the backend enum.

## class `PendingSpeakerTagAnswer`

An answer shown on the card but not sent yet: it commits when its Undo window closes.

## class `SpeakerTagPromptsProvider extends BaseProvider`

Drives the "Help Omi recognize voices" card: a small daily set of short clips
from the last 48 hours, answered one at a time. The server owns eligibility and
pacing; this provider only asks once per app session window and reports what
the user saw, played and answered.

### `_cancelAnsweredHold()`

### `reportShown()`

Called once the card is actually on screen; starts the server's daily cooldown.

### `togglePlay(GeneratedSpeakerTagPrompt prompt)`

### `undoPending()`

### `_advance()`

### `close()`

The user closed the card. An unanswered set counts toward the server's back-off. A staged
answer waits for the existing Undo window; the toast commits it only when that window closes.

### `loadSettings()`

### `setSpeakerTagPromptsEnabled(bool enabled)`

### `clearUserData()`

### `dispose()`

### `_kind(String kind) => switch (kind)`

### `_answerKind(String kind) => switch (kind)`
