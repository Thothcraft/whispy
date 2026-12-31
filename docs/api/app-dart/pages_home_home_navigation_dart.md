# `home_navigation.dart`

<small>`pages/home/home_navigation.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/home/home_navigation.dart)</small>

## Functions

### `register(HomeRouteOpener opener)`

Called by the Home page in `initState` / `dispose`.

### `unregister(HomeRouteOpener opener)`

### `returnHome(BuildContext context)`

Leaves the current flow and shows Home: pops to the existing Home when there is one, otherwise
replaces the whole stack with a fresh Home (a flow that started outside Home, e.g. onboarding).
