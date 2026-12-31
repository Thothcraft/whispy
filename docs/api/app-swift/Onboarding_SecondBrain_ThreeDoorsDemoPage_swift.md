# `ThreeDoorsDemoPage.swift`

<small>`Onboarding/SecondBrain/ThreeDoorsDemoPage.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Onboarding/SecondBrain/ThreeDoorsDemoPage.swift)</small>

## enum `ThreeDoorsDemoPage`

The onboarding ask-demo page: three riddle doors bundled as `Resources/three-doors.html`.

The step opens it in the user's default browser so the real floating bar, push-to-talk, and
screen capture see it exactly like any other page. The page's "Stuck? Hold ⌥ and say…" hint
must show the push-to-talk chord the user actually chose, so the bundled template is rendered
with that chord into a per-user cache file and *that* file is opened. (A URL fragment is not
reliable here: Launch Services drops fragments when handing a `file:` URL to a browser.)
