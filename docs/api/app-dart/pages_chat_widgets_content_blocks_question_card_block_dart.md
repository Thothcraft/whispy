# `question_card_block.dart`

<small>`pages/chat/widgets/content_blocks/question_card_block.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/chat/widgets/content_blocks/question_card_block.dart)</small>

## class `QuestionCardBlock extends StatelessWidget`

Renders a `questionCard` block: the question plus its prepared answers.

Tapping an option sends its `preparedAnswer` as a normal chat message — the
same path the initial suggestion chips already use — so the runtime stays
authoritative for what an answer means. A deferral option is not special:
it sends its own prepared answer. Once `selectedOptionId` is set the card
keeps the question readable and shows only the chosen option, disabled, so
no stale chip ever looks tappable.

### `build(BuildContext context)`
