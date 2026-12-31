# `conversation_speakers.dart`

<small>`backend/schema/conversation_speakers.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/schema/conversation_speakers.dart)</small>

## class `ConversationSpeakers`

What a conversation's `speaker_id` values mean. Server-authored.

Capture restarts its speaker numbering on every reconnect, provider
failover and uploaded audio chunk, so the raw ids of a long recording can
number in the thousands for a handful of people. Only a resolved or single
capture diarization makes ids countable as people; everything else is not.
