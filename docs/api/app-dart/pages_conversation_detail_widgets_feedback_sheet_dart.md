# `feedback_sheet.dart`

<small>`pages/conversation_detail/widgets/feedback_sheet.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/feedback_sheet.dart)</small>

## enum `FeedbackReasonPopulation`

Which half of [MobileFeedbackReason] a feedback sheet offers: one population
for summary usefulness, one for recording/transcription quality.

## class `_FeedbackReasonSheet extends StatelessWidget`

### `_choose(BuildContext context, int value, MobileFeedbackReason? reason)`

### `build(BuildContext context)`

## Functions

### `feedbackReasonsFor(FeedbackReasonPopulation population) => switch (population)`

### `feedbackReasonLabel(AppLocalizations l10n, MobileFeedbackReason reason) => switch (reason)`
