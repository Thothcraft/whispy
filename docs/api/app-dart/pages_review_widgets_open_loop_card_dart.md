# `open_loop_card.dart`

<small>`pages/review/widgets/open_loop_card.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/review/widgets/open_loop_card.dart)</small>

## class `OpenLoopQuestionCard extends StatelessWidget`

One open-loop card from "Questions for you": the question and context line
the card writer rendered, shown verbatim, plus the only three answers a
card accepts. Unlike review questions there is no detail sheet — a card is
self-contained by contract, and the evidence behind it stays server-side.

### `build(BuildContext context)`

### `_answers(BuildContext context)`

## Functions

### `answerOpenLoopCard(BuildContext context, OpenLoopCard card, OpenLoopAction action)`

Sends [action] for [card] through the shared provider; says so if it did not
save. The message follows this request's outcome, per card: a 409 means the
card was answered elsewhere, anything else is a failed send.
