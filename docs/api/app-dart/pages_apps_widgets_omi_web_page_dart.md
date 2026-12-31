# `omi_web_page.dart`

<small>`pages/apps/widgets/omi_web_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/apps/widgets/omi_web_page.dart)</small>

## class `OmiWebPage extends StatefulWidget`

A pushed page that shows one web page in the app (referral program, an app's home page).

* Leading back goes back within the page's own history first, then leaves — the same as
Android system back. (While there is web history the iOS edge swipe is held so it cannot
skip past it.)
* First load shows a spinner; a failed main-frame load shows the reason and **Try Again**.

## class `_OmiWebPageState extends State<OmiWebPage>`

### `initState()`

### `setState(()`

### `_retry()`

### `build(BuildContext context)`
