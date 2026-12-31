# `capture_continuity_dogfood_banner.dart`

<small>`pages/conversations/widgets/capture_continuity_dogfood_banner.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/widgets/capture_continuity_dogfood_banner.dart)</small>

## class `CaptureContinuityDogfoodBanner extends StatelessWidget`

Debug and TestFlight builds only: a connected pendant whose audio nobody
records. The monitor raises the alert only in those builds, so store users
never see this, and the text is deliberately not localized (dogfood
diagnostics, like the debug log tools).

### `build(BuildContext context)`
