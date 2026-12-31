# `omi_dialogs.dart`

<small>`ui/feedback/omi_dialogs.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/ui/feedback/omi_dialogs.dart)</small>

## class `OmiDialogAction`

One button in an [OmiAlertDialog].

## class `OmiAlertDialog extends StatelessWidget`

The adaptive alert dialog every Omi confirmation and alert is drawn with.

### `build(BuildContext context)`

### `_body(BuildContext context)`

## class `OmiConfirmResult`

Result of [showOmiConfirmWithOptOut].

## class `_OmiConfirmMenuLayout extends SingleChildLayoutDelegate`

Places the confirm menu against its anchor: trailing edges lined up, 8pt below (or above), and
never closer than 16pt to the screen's edges or the safe area.

### `getConstraintsForChild(BoxConstraints constraints)`

### `getPositionForChild(Size size, Size childSize)`

## class `_OmiConfirmMenu extends StatefulWidget`

The menu [showOmiConfirmMenu] shows: frosted, with the consequence on top, the opt-out toggle,
and the destructive action in its own group.

## class `_OmiConfirmMenuState extends State<_OmiConfirmMenu>`

### `build(BuildContext context)`

## class `_OmiMenuItem extends StatelessWidget`

One ≥44pt row of the confirm menu. A [checked] row is a toggle with a leading checkmark.

### `build(BuildContext context)`

## class `OmiCheckboxRow extends StatelessWidget`

A checkbox with its label as one ≥44pt tappable row (the label toggles it too).

The box sits right beside its label, drawn in the surrounding text colour so it reads on light
and dark surfaces.

### `build(BuildContext context)`

## class `_OmiCheckBox extends StatelessWidget`

The 18pt rounded box of [OmiCheckboxRow]: an outline in [ink] when off, filled with a check
when on.

### `build(BuildContext context)`

## class `OmiDialogCard extends StatelessWidget`

A dialog that holds a control (the "Don't ask again" row): Omi's own card, on every platform.

Its width follows the screen, 32pt in from each side and at most 400pt. Title, message and
[content] are centred, like the system alerts beside it, and scroll at large text sizes. The buttons are plain text in a bar
along the bottom, split by hairlines like an iOS alert: a destructive action red, the default
choice bold. Two buttons sit side by side and stack, the action on top, when a label would not
fit.

### `build(BuildContext context)`

## class `_OmiDialogCardButtons extends StatelessWidget`

### `_button(OmiDialogAction action)`

### `build(BuildContext context)`

### `LayoutBuilder(builder: (context, constraints)`

### `fits(OmiDialogAction action)`

## Functions

### `omiUsesCupertinoDialogs(BuildContext context)`

Whether dialogs on this [context] use the Cupertino look.

Reads the theme's platform (not `dart:io`) so tests can pin it with `debugDefaultTargetPlatformOverride`.
