# `app_actions.dart`

<small>`pages/apps/widgets/app_actions.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/apps/widgets/app_actions.dart)</small>

## class `AppListActionButton extends StatefulWidget`

The action button on an app row in the store, the same everywhere a row appears.

* enabled → **Open**, which opens the app ([onOpen]);
* can be enabled with a tap → **Enable**, which asks for data access when the app works outside
Omi ([confirmAppDataAccess]) and enables it in place, spinning until the server answers;
* needs payment or setup ([appNeedsDetailToEnable]) → **View**, which opens the app's detail
page where that happens.

The button is compact (36 pt tall in a 48 pt target) and as wide as its label.

## class `_AppListActionButtonState extends State<AppListActionButton>`

### `_enable()`

### `build(BuildContext context)`

## Functions

### `appNeedsDetailToEnable(App app)`

Whether enabling [app] needs more than a tap: a paid app the reader has not bought, or an
integration with setup steps. Those are enabled from the app's detail page.

### `confirmAppDataAccess(BuildContext context, App app)`

The one consent question before an app that works outside Omi receives the reader's data.

Resolves `true` straight away for apps that stay inside Omi. Otherwise asks
"Allow {app} Access?" with what leaves Omi and where it goes, and resolves `true` only when the
reader chose Enable.
