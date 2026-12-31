# `omi_sheet.dart`

<small>`ui/components/omi_sheet.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/ui/components/omi_sheet.dart)</small>

## class `OmiSheetRoute <T> extends ModalBottomSheetRoute<T>`

A modal bottom sheet route whose background is [surface], read each time the sheet builds.

The framework route stores `backgroundColor` once; its page re-reads it whenever the theme
changes, so resolving the colour here keeps an open sheet on the current palette.

## class `OmiSheetScaffold extends StatelessWidget`

The inside of an Omi sheet: optional title row with a trailing close X, the content, and the
bottom safe-area and keyboard insets.

[showOmiSheet] wraps its builder in this already. Use it directly only when a sheet must be
presented some other way (a `DraggableScrollableSheet`, a nested navigator) but should look
the same.

### `build(BuildContext context)`
