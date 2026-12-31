# `ActivityHubTab.swift`

<small>`MainWindow/QueryShell/ActivityHubTab.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/QueryShell/ActivityHubTab.swift)</small>

## struct `ActivityHubTab : View`

The Activity destination inside the Memory hub: the chronological spine that used to be Home's
landing surface, wearing the same panel chrome (time filter, kind chips, corpus count) it wore
there. Home now lands in the conversation (`QueryShellMode.homeDefault`); this is where the
timeline went.

Deliberately **not** `QueryShellHome`: that surface is the app's one chat destination (INV-NAV-1)
and mounts the one composer. This host has no composer and no answer mode — it is the `.results`
body only, so the hub cannot grow a second chat.
