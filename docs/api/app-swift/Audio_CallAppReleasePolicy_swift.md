# `CallAppReleasePolicy.swift`

<small>`Audio/CallAppReleasePolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Audio/CallAppReleasePolicy.swift)</small>

## enum `CallAppReleasePolicy`

Which native call apps end the call when they release the microphone.

Browsers are never listed: they drop mic input when a call is muted while the call continues.
Entries come from `desktop/macos/scripts/call-app-catalog/catalog.json`, which records the
evidence for each one. `score.py --apply` regenerates the block below from it (the weekly
scoring job proposes changes as a PR); `test_call_app_catalog.py` fails if they disagree.
