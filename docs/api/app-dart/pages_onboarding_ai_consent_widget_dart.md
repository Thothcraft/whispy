# `ai_consent_widget.dart`

<small>`pages/onboarding/ai_consent_widget.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/onboarding/ai_consent_widget.dart)</small>

## class `AiConsentWidget extends StatefulWidget`

The data-and-AI consent step. Agree continues; "Use a Different Account" signs out and goes
back to sign-in, so someone on the wrong account (or who does not consent) is never stuck here.

## class `_AiConsentWidgetState extends State<AiConsentWidget>`

### `_confirmUseDifferentAccount()`

Signing out here also resets this phone's settings, so it asks first (ux-contract §4, D5).

### `initState()`

### `dispose()`

### `build(BuildContext context)`
