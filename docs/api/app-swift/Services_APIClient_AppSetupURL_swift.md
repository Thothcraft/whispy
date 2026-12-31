# `AppSetupURL.swift`

<small>`Services/APIClient/AppSetupURL.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Services/APIClient/AppSetupURL.swift)</small>

## enum `AppSetupURL`

`uid` hand-off for external-integration setup URLs.

`authSteps[].url` and `setupCompletedUrl` come from third-party app
manifests and may already carry their own query (`?state=...`) or a
fragment. Naively concatenating `"?uid=\(uid)"` onto such a URL produces
`https://x/setup?a=b?uid=u`, where `uid` lands inside another parameter's
value and the provider never sees it — so the browser opens an
unattributed setup page and `isAppSetupCompleted` polls a URL that can
never report completion.

The uid item is appended to the raw `percentEncodedQuery` bytes rather
than through `queryItems`: reading `queryItems` decodes and re-encodes the
existing query, which can rewrite percent-encoded characters a provider
signature depends on. Any `uid` the base already carries is dropped so the
handed-off value is unambiguous.
