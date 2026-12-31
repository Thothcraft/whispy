# `omi_edit_sheet.dart`

<small>`ui/components/omi_edit_sheet.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/ui/components/omi_edit_sheet.dart)</small>

## class `OmiEditSheet extends StatefulWidget`

The shell of an editing sheet: surface, drag handle, title row with [actions] and a trailing
close X, keyboard and safe-area insets — plus the dirty guard.

While [isDirty] is true, system back, a tap on the scrim, the close X and a swipe down all ask
[confirmDiscardChanges] before the sheet closes. A clean sheet just closes. Save and Cancel
buttons inside [child] call `Navigator.pop` directly, which is never guarded.

It paints its own surface, so it also works under a plain transparent `showModalBottomSheet`
(the guard and the swipe then still apply to the content); prefer [showOmiEditSheet].

## class `_OmiEditSheetState extends State<OmiEditSheet>`

### `dispose()`

### `_onPopBlocked()`

### `_requestClose()`

### `_onDragUpdate(DragUpdateDetails details)`

### `_onDragEnd(DragEndDetails details)`

### `build(BuildContext context)`

## class `OmiUnsavedChangesGuard extends StatelessWidget`

The dirty guard for an editor that is not a sheet: a full-page form or an inline editor
(ux-contract §2). While [isDirty], back, the iOS edge swipe and system back ask
[confirmDiscardChanges]; Discard leaves, Keep Editing stays. A clean editor just closes.

### `build(BuildContext context)`

## Functions

### `confirmDiscardChanges(BuildContext context)`

Asks "Discard changes?" with Discard (destructive) and Keep Editing. Resolves `true` when the
reader chose Discard.
