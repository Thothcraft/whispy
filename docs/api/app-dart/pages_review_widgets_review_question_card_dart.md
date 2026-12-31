# `review_question_card.dart`

<small>`pages/review/widgets/review_question_card.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/review/widgets/review_question_card.dart)</small>

## class `ReviewQuestionCard extends StatelessWidget`

One question from the Review queue, the same everywhere it appears (Review, a transcript, a
person page): a leading control, the one-line question, a chevron, and one row of quick answers.

Tapping anything but a quick answer or the play button opens the detail sheet, which holds the
evidence and every answer.

### `build(BuildContext context)`

### `_quickAnswers(BuildContext context)`

## Functions

### `answerReviewItem(BuildContext context, ReviewItem item, ReviewAnswer answer)`

Sends [answer] for [item] through the shared provider; says so if it did not save.
