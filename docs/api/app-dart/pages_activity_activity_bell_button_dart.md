# `activity_bell_button.dart`

<small>`pages/activity/activity_bell_button.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/activity/activity_bell_button.dart)</small>

## class `ActivityBellButton extends StatelessWidget`

Home's bell: always there, so the header never shifts, with a dot only when Activity holds
something new worth opening (see [ActivitySeen]). No count: nothing in Activity is owed.

The dot lights for exactly four things: a new recap, work the server gave up on that the user
has not seen yet, a v3 conversation that failed and left Home for Activity, and an unseen capture
problem (full phone disk, stalled upload, or a pendant
that stopped sending audio). The latter two use the warning color. Home has no capture banner,
so this dot is how a stalled pendant reaches a reader who is not on the live page.

### `build(BuildContext context)`
