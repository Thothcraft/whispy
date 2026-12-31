# `SBOnboardingModel.swift`

<small>`Onboarding/SecondBrain/SBOnboardingModel.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/SecondBrain/SBOnboardingModel.swift)</small>

## enum `SBOnboardingLanguageCopy`

## struct `SBOnboardingWidgetShape : Equatable`

The height-relevant identity of a step's widget — see `SBOnboardingModel.widgetShape`.

A value type rather than a set of `onChange`s in the view, so "the widget grew, scroll to it" is
one rule with one place to add the next widget's state to, instead of a modifier per `@Published`
property that someone has to remember.

## class `SBOnboardingModel : ObservableObject`

## enum `CaptureSelection : Equatable`

## enum `Step : Int, CaseIterable`

## struct `Msg : Identifiable`

## enum `PermState : Equatable`

### `message(for step: Step)`

### `begin()`

### `streamMessage(for step: Step)`

### `advance(userAnswer: String?, to next: Step)`

### `goBack()`

Return to the stage shown before this one (never a skipped permission step)
without discarding any answer the user already supplied. The conversational transcript stays
intact; the re-rendered widget is the editable source of truth for that
stage, so a user can revise (for example) Student to Founder.

### `answerPromise()`

### `answerName()`

### `pickHowHeard(_ source: String)`

Record the acquisition source (analytics + backend, like the legacy step),
then move on.

### `pickLanguage(code: String, name: String)`

Set the user's spoken language locally + on the backend (mirrors the legacy
confirmLanguages, single-primary). Advances optimistically.

### `prefillDetectedLanguage()`

Auto-detect the Mac's language and pre-fill it so the picker defaults to it
(the user can still type to change). Only fills an empty field once.

### `answerLanguageText()`

### `pickRole(_ r: String)`

### `answerRoleText()`

### `capture(_ selection: CaptureSelection)`

### `finishReferral()`

### `finishOnboardingHandoff(clearOnboardingChatFlag: Bool)`

The one handoff both exit paths run when onboarding ends.

`skip()` and `complete()` used to carry byte-identical
copies of this sequence, which is how the post-onboarding guidance came to
be produced by neither: there was no single place that owned "onboarding is
over, hand the user to the app". There is now, so a step added here can
never reach one door and not the other.

`clearOnboardingChatFlag` is the only real difference between the two
paths, and it is ordered exactly where each path had it.

### `skip()`

Skip the rest of onboarding: mark it complete and drop straight to the Chat
tab (with the personalized opener), without force-enabling capture or screen
analysis the user chose to bypass. They can turn those on later.

## enum `LocalFileProfileState : Equatable`
