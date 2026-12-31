# `ProactiveTaskExecute.swift`

<small>`FloatingControlBar/ProactiveTaskExecute.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/ProactiveTaskExecute.swift)</small>

## enum `ProactiveTaskExecute`

Prompt fragments for the "Execute" button on a proactive task notification.

The floating-bar agent normally lives under a concise presentation prompt.
An explicit **Execute** click supplies durable task intent while the kernel
still owns routing, clarification, and capability authorization.

`systemPromptSuffix` is appended after the main system prompt so it takes
precedence over the floating-bar concise-answer rules, and `buildQuery`
rewrites the prompt as an imperative.
