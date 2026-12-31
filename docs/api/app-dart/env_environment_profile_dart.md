# `environment_profile.dart`

<small>`env/environment_profile.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/env/environment_profile.dart)</small>

## enum `AppEnvironmentProfile`

The supported mobile trust/data planes.

A profile is intentionally selected at build time. The default for the
`dev` flavor is local emulators; access to production Firebase identity and
data requires the explicit `mobile_beta` profile.
