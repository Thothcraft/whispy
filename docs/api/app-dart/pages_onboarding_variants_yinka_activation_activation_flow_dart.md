# `activation_flow.dart`

<small>`pages/onboarding/variants/yinka/activation/activation_flow.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/variants/yinka/activation/activation_flow.dart)</small>

## enum `ActivationStage`

The stages of the first-run activation, in order. Some are skipped: [microphone] with an Omi (or
when already allowed), [taskList] when Omi found no tasks. How to wear and use an Omi is the
device tutorial Home shows after onboarding.

## class `ActivationFlow extends StatefulWidget`

Shows people what Omi does with their own words, then hands over to the paywall and Home.

Everyone sees "Let's try Omi." and then says a few
sentences. Omi turns them into a summary and to-dos (a real conversation, first on Home), then
come a congratulations screen, the rating ask and the paywall. Skipping the dictation shows a
welcome card on Home instead.

## class `_ActivationFlowState extends State<ActivationFlow>`

### `_go(ActivationStage next)`

### `_needsMicrophone()`

The wearable was not streaming and the phone microphone is not allowed yet.

### `_afterIntro()`

### `_allowMicrophone()`

### `_skipped()`

### `_dictated(String heard, Future<ActivationResult> result)`

### `_newCapture(BuildContext context)`

### `_afterRating()`

### `build(BuildContext context)`

## class `_Stage extends StatelessWidget`

Every titled activation screen. The title has one size and one height throughout, so moving from
step to step only changes what is under it. [bottomHeight] fixes the area under the body (so the
body sits in the same place on screens that share it); [bodyAtTop] puts the body right under
the title instead of in the middle.

### `build(BuildContext context)`

## class `_ContinueButton extends StatelessWidget`

### `build(BuildContext context)`

## class `_IntroLine extends StatefulWidget`

"Let's try Omi." Word by word, then moves on by itself. Nothing to tap.

## class `_IntroLineState extends State<_IntroLine>`

### `initState()`

### `dispose()`

### `build(BuildContext context)`

## class `_MicVisual extends StatelessWidget`

The microphone ask: the dark round control and soft ripple of the listening screen that follows,
so allowing the microphone feels like the first step of talking to Omi.

### `build(BuildContext context)`

## class `_WordsCard extends StatelessWidget`

The card that holds the reader's words, the same on the dictation and "Summarizing…" screens so
it reads as one card.

## class `_DictationStep extends StatefulWidget`

"Tell Omi about your day": a card that fills with the reader's words, Skip (grey, top right) and
a round ✓ (done, enabled once Omi has heard something).

## class `_DictationStepState extends State<_DictationStep>`

### `initState()`

### `setState(()`

### `_onWords()`

A light tap when the first words land: the moment Omi visibly understood.

### `dispose()`

### `_done()`

### `_skip()`

### `build(BuildContext context)`

## class `_WayOn extends StatelessWidget`

The dictation's bottom when listening failed or nothing came through: what went wrong, in one
quiet line, and Continue (the same as Skip: the hooray, with a welcome card left for Home).

### `build(BuildContext context)`

## class `_ListeningControl extends StatelessWidget`

The bottom of the dictation step, in the style of Connect Omi: soft rings around one round ✓
while Omi listens, and one quiet line under it. ✓ stays grey until Omi has heard something.

### `build(BuildContext context)`

## class `_LevelMeter extends StatelessWidget`

Four small bars that move with the voice, next to "Listening".

### `build(BuildContext context)`

## class `_SummaryCard extends StatefulWidget`

What Omi made of the words, built in front of the reader the way it appears on Home: the emoji
pops in, the title and "Just now" rise, a line draws across, the summary writes itself, and the
reader's own words wait underneath behind "Transcript".

When Omi could not make notes, the card holds the reader's words alone.

## class `_SummaryCardState extends State<_SummaryCard>`

### `initState()`

### `dispose()`

### `build(BuildContext context)`

### `_transcriptToggle(AppLocalizations l10n)`

## class `_TasksCard extends StatefulWidget`

The to-dos Omi caught, sliding in one by one with a tap each, then "Saved to your tasks".

## class `_TasksCardState extends State<_TasksCard>`

### `initState()`

### `dispose()`

### `build(BuildContext context)`

### `_arriving(double p, String text)`

One task sliding in from the right with a brief highlight behind it as it lands.

## class `_QuietSkip extends StatelessWidget`

Skip in the top right, in grey: there if needed, without competing with the dictation.

### `build(BuildContext context)`

## class `_Hooray extends StatefulWidget`

"You're all set": the title in its usual place, and close under it a check that pops in with a
burst of confetti. One Continue.

## class `_HoorayState extends State<_Hooray>`

### `initState()`

### `dispose()`

### `build(BuildContext context)`

## class `_RatingAsk extends StatefulWidget`

After the celebration: "Enjoying Omi so far?" with five gold stars popping in one by one under
it, both above where the App Store rating pop-up opens by itself. The paywall follows once the
pop-up is closed (or Continue, if it never showed).

## class `_RatingAskState extends State<_RatingAsk> with WidgetsBindingObserver`

### `initState()`

### `dispose()`

### `_requestReview()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `_leave()`

### `_continue()`

Continue always reaches [widget.onDone], so a failed save can be retried.

### `build(BuildContext context)`

### `_buildStage(BuildContext context)`
