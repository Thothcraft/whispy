# `review_item_sheet.dart`

<small>`pages/review/review_item_sheet.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/review/review_item_sheet.dart)</small>

## class `ReviewItemDetail extends StatelessWidget`

The body of the detail sheet. Public so the visual audit can render it without a route.

### `build(BuildContext context)`

## class `_EvidenceBox extends StatelessWidget`

### `build(BuildContext context)`

## class `_Actions extends StatelessWidget`

### `build(BuildContext context)`

## class `_SpeakerDetail extends StatefulWidget`

## class `_SpeakerChoice`

## class `_SpeakerDetailState extends State<_SpeakerDetail>`

### `initState()`

### `_someoneElse()`

"Someone Else…": the shared picker searches every person, so an existing speaker can be
picked by id instead of a lookalike new name.

### `setState(()`

### `build(BuildContext context)`

## class `_TranscriptLineView extends StatelessWidget`

### `build(BuildContext context)`

## class `_Waveform extends StatelessWidget`

Decorative bars for a clip. They brighten while it plays; they do not track the audio.

### `build(BuildContext context)`

## class `_TaskDetail extends StatefulWidget`

## class `_TaskDetailState extends State<_TaskDetail>`

### `dispose()`

### `_pickDue()`

### `build(BuildContext context)`

## class `_FieldRow extends StatelessWidget`

A labelled value on the sheet's raised surface; tappable when [onTap] is set.

### `build(BuildContext context)`

## class `_SamePersonDetail extends StatelessWidget`

### `build(BuildContext context)`

## class `_EntityColumn extends StatelessWidget`

### `build(BuildContext context)`

## class `_SpellingDetail extends StatefulWidget`

## class `_SpellingDetailState extends State<_SpellingDetail>`

### `dispose()`

### `build(BuildContext context)`

## class `_ProposalDetail extends StatelessWidget`

### `build(BuildContext context)`

## class `_ProposalValue extends StatelessWidget`

### `build(BuildContext context)`

## Functions

### `showReviewItemSheet(BuildContext context, ReviewItem item)`

The one detail sheet every Review question opens: the question, the evidence (the only part
that differs by kind), and every answer. The sheet returns to whatever screen opened it.

### `_send(BuildContext context, ReviewItem item, ReviewAnswer answer, VoidCallback onDone)`
