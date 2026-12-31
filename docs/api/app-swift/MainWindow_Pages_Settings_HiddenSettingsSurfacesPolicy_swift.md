# `HiddenSettingsSurfacesPolicy.swift`

<small>`MainWindow/Pages/Settings/HiddenSettingsSurfacesPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/Settings/HiddenSettingsSurfacesPolicy.swift)</small>

## enum `HiddenSettingsSurfacesPolicy`

The deliberately hidden Settings surfaces (Nik, 2026-08-25) and the controls
that used to reach them. This is the seam production views consult, so the
hide is enforced by one typed decision instead of scattered comment-outs —
and so a test can pin the decision itself: restoring the gear or the
deep-link highlight requires flipping a value a regression test owns.
Do NOT flip these without asking Nik: 73c7f85fbc already "fixed back" a
previous hide that looked like dead code.

## struct `TasksHeaderSettingsGear : View`

The Tasks-header settings gear as a component, so its visibility decision is
exercised by hosting the REAL view in a test rather than by reading source.
`visible` defaults to the policy; tests force it on to prove the probe can
see the gear when it exists, making the production-default absence meaningful.

## enum `SettingsDeepLinkTransition`

The `.navigateToTaskSettings` transition as data: the section to open and
what (if anything) to highlight. `SettingsPage.onReceive` applies exactly
this value, so the test drives the production transition, not a copy.
