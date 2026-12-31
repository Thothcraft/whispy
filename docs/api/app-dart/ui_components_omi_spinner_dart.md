# `omi_spinner.dart`

<small>`ui/components/omi_spinner.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/ui/components/omi_spinner.dart)</small>

## enum `OmiSpinnerSize`

Spinner sizes. [small] sits inside a button or row, [regular] is a section or page load,
[large] is a blocking overlay.

## class `OmiSpinner extends StatelessWidget`

The one activity indicator: white, 2pt stroke, three sizes.

Use it for every spinner — in a button, a row, a list footer, an overlay. For a page body that
is loading for the first time use [OmiLoadingState], which centres a regular spinner with an
optional label. Never scale a spinner with `Transform.scale`; pick a size.

### `build(BuildContext context)`
