# `chat_apps_problem.dart`

<small>`pages/settings/chat_apps/chat_apps_problem.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/chat_apps/chat_apps_problem.dart)</small>

## enum `ChatAppsProblem`

Why a chat-app action failed, in the reader's terms.

### `fromApi(ApiProblem problem) => switch (problem.kind)`

### `message(BuildContext context)`

## class `ChatAppsProblemLine extends StatelessWidget`

An inline, announced error line inside a sheet.

### `build(BuildContext context)`

## Functions

### `closeConnectSheetOnWaitlist(BuildContext context)`

Closes a connect sheet after minting answered 409: the person is on the channel's waitlist,
which the page row now shows. Confirms it instead of showing an error.
