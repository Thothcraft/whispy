# `message_event.dart`

<small>`backend/schema/message_event.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/schema/message_event.dart)</small>

## class `MessageEvent`

## class `UnknownEvent extends MessageEvent`

## class `ConversationSessionEvent extends MessageEvent`

The exact server recording bound to the authenticated listen connection.

## class `MessageServiceStatusEvent extends MessageEvent`

## class `ConversationProcessingStartedEvent extends MessageEvent`

## class `ConversationEvent extends MessageEvent`

## class `LastConversationEvent extends MessageEvent`

## class `TranslationEvent extends MessageEvent`

## class `PhotoProcessingEvent extends MessageEvent`

## class `PhotoDescribedEvent extends MessageEvent`

## class `SpeakerLabelSuggestionEvent extends MessageEvent`

### `empty()`

## class `OnboardingQuestionEvent extends MessageEvent`

## class `OnboardingQuestionAnsweredEvent extends MessageEvent`

## class `OnboardingCompleteEvent extends MessageEvent`

## enum `FreemiumAction`

Freemium action types sent by backend

### `fromString(String? value)`

## class `FreemiumThresholdReachedEvent extends MessageEvent`

Freemium: Sent when user's credits are approaching the limit (e.g., 3 minutes remaining)
Includes action type to tell the app what the user needs to do (if anything)

## class `SttCapLiveHeldEvent extends MessageEvent`

UI acknowledgement of audio durably saved by this listen connection.

## class `SegmentsDeletedEvent extends MessageEvent`
