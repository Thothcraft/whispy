# `build_provenance.dart`

<small>`utils/build_provenance.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/build_provenance.dart)</small>

## class `BuildProvenance`

Compile-time identity of the running binary.

[gitSha] and [buildNumber] come from `--dart-define=OMI_GIT_SHA` /
`OMI_BUILD_NUMBER` (and `OMI_GIT_DIRTY=true` when a *tracked* file differs
from HEAD). When a define is omitted the accessor is `'unknown'` — never an
empty string, so a PostHog / Crashlytics query for a real SHA cannot collide
with a local `flutter run` that forgot the flags.

### `_resolveSha(String sha, bool dirty)`
