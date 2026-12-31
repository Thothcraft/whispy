# `PostOnboardingPromptViews.swift`

<small>`PostOnboardingPromptViews.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/PostOnboardingPromptViews.swift)</small>

## struct `TryAskingPopupView : View`

The first thing a new user sees once onboarding closes.

Modelled on the "How would you like to use Flow first?" card: pick one of the things people
actually come to Omi for, see where it happens, press one button and be there. It used to list
orientation cues and generic questions, which told the user what they *could* ask and left them on
an empty Home to work out where. Every case here is a concrete place — a Minecraft world, a Figma
file, a compose box, a product page — and "Try it now" opens it with the question already in the
bar, so the first ask is grounded in a screen with something on it.

Escapable three ways (the close button, Esc, or trying a case) and never shown again once
dismissed. Deliberately **not** by clicking the dim: this is the first thing a new user sees, and
one stray click must not throw it away for good.

## struct `PromptSuggestionBanner : View`
