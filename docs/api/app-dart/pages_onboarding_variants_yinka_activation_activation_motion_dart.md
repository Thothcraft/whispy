# `activation_motion.dart`

<small>`pages/onboarding/variants/yinka/activation/activation_motion.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/variants/yinka/activation/activation_motion.dart)</small>

## class `ReadAlongCard extends StatefulWidget`

The dictation card. Before Omi's words come back (they come a sentence at a time), the script
lights up word by word while the reader's voice is heard, with a soft tick per word, and waits
when they pause. When a sentence arrives it either confirms the script (the lit words turn solid)
or, when the reader said something else, their own words ink in instead. A waveform along the
bottom moves with the voice from the first moment.

## class `_ReadAlongCardState extends State<ReadAlongCard> with SingleTickerProviderStateMixin`

### `initState()`

### `dispose()`

### `_onLive()`

### `setState(()`

### `_flashOf(int i)`

1 the moment a word is heard by Omi, easing to 0 over [_flash]; 0 when not flashing.

### `_tick(Duration now)`

### `_wordTick()`

### `build(BuildContext context)`

### `_scripted(bool reduce)`

### `_word(int i, bool reduce)`

Three clear states: not said yet (faint), heard by the microphone but not yet by Omi (grey),
and heard by Omi (full ink, arriving with a flash behind it).

### `_own(bool reduce)`

## class `_Waveform extends CustomPainter`

Rounded bars of the last couple of seconds of voice, newest on the right.

### `paint(Canvas canvas, Size size)`

## class `CompactingCard extends StatefulWidget`

"Summarizing…": the reader's words stay in the same card and visibly condense. Filler words fade
and fold away, the words that matter draw together and darken, and the card shrinks around them;
then a light passes over what is left while Omi finishes.

## class `_CompactingCardState extends State<CompactingCard> with TickerProviderStateMixin`

### `initState()`

### `dispose()`

### `build(BuildContext context)`

### `_dropped(int i, double f)`

Each dropped word starts going a little after the one before, so the folding travels along.

### `_kept(int i, double f)`

### `_withSweep(Widget child)`

## class `CondensingControl extends StatefulWidget`

Where the ✓ was while Omi writes: the same dark circle, holding three lines that shorten into
one and grow back, over and over — notes condensing.

## class `_CondensingControlState extends State<CondensingControl> with SingleTickerProviderStateMixin`

### `dispose()`

### `build(BuildContext context)`

## class `_CondensingLines extends CustomPainter`

### `paint(Canvas canvas, Size size)`

## class `SummaryReveal extends StatefulWidget`

The summary's entrance: the card comes up out of a soft blur, then a light passes across it once.

## class `_SummaryRevealState extends State<SummaryReveal> with SingleTickerProviderStateMixin`

### `initState()`

### `dispose()`

### `build(BuildContext context)`

## class `SummaryText extends StatelessWidget`

The summary in the onboarding card, written in word by word ([t] 0→1) across its lines, in a
box that never grows past [maxHeight]: longer notes scroll inside it, with a fade at the bottom.

### `build(BuildContext context)`

## Functions

### `summaryLines(String markdown)`
