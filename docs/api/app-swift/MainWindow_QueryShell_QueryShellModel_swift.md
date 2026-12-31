# `QueryShellModel.swift`

<small>`MainWindow/QueryShell/QueryShellModel.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/QueryShell/QueryShellModel.swift)</small>

## enum `QueryShellKind : String, CaseIterable, Identifiable, Sendable`

The type filter the chips select. `all` is not "no filter" — it is the merged view, which is the
point of the surface: one spine where a conversation, the memory it produced and the screen you
were on sit together.

## enum `QueryShellRange : String, CaseIterable, Identifiable, Sendable`

How far back the panel is looking. The `Filter ›` control's one job.

A time window rather than a second list of types: the chips already answer "what kind of thing",
and the question they cannot answer — the only one a capture log is routinely asked — is "when".

### `earliest(now: Date = Date(), calendar: Calendar = .current)`

The earliest instant this range admits, or `nil` for all of it.

### `admits(_ date: Date, now: Date = Date(), calendar: Calendar = .current)`

## struct `QueryShellRequest : Equatable, Sendable`

What the query bar is asking for. **This is the seam.** The panel body is handed one of these and
nothing else: it never reads the text field, and the bar never reaches into the body's list.

### `admits(kind candidate: QueryShellKind, at date: Date, now: Date = Date())`

Whether a candidate of `kind` created at `date` survives this request's non-textual filters.
The text match belongs to the body, which knows what fields a row actually has.

## struct `QueryShellFilters : Equatable, Sendable`

**The half of a request the shell owns.**

The other half — the text — belongs to `ChatProvider.composerDraft`, which is what the composer
renders, what persistence restores and what the automation bridge writes. It is deliberately absent
here: this surface stored its own copy of the query text once, and the copy the bridge wrote and
the copy the bar drew were different variables behind one apparent control. A request is therefore
*assembled* from the draft plus these, never stored whole.

## extension `QueryShellRequest`

## enum `QueryShellMode : Equatable, Sendable`

Which body the panel is hosting. **Asking is a mode of the same query, not a destination** — the
window does not navigate, the panel keeps its frame and its corner, and only what is inside it
swaps. What *does* move is the composer: see `QueryComposerPlacement`.

## enum `QueryShellComposerAutomation`

## enum `ChatComposerAutomationSnapshot`

Shape `chat_composer_snapshot` returns. One function so the handler and the tests cannot disagree
about placeholder/mode.

## enum `QueryComposerPlaceholder`

**What the empty composer says.**

The chat composer used to say `Ask a follow-up…` whenever it stood under the conversation,
including the moment after the reader cleared it: an invitation to follow up on nothing. It now
says the one thing it always means — `Ask Omi` — whatever the transcript holds. Only the search
placement carries a different prompt, because it is a different control.

## enum `HomeBridgeIntent : CaseIterable, Sendable`

The `home_*` bridge actions, as the search-text transition each one promises.

Home's mode is derived from the search text, so a bridge action that promises the conversation
(`home_open_chat`, `home_ask`, `home_close_panel`) must clear the search — otherwise it reports
success while its effect stays hidden behind the results panel the user was filtering. One pure
function, so the handlers and the tests cannot disagree about which actions collapse the search.

### `searchTextAfter(_ current: String)`

The search text after this intent runs. Everything that lands the user in the conversation
clears it; staging an attachment narrows nothing and keeps the search where it was.

## enum `QueryComposerPlacement : Equatable, Sendable`

**Where the one composer is standing.**

While you are searching, a field above the panel is the right arrangement: you type at the top
and the rows underneath redraw, so the control sits above the thing it filters. Once you have
asked something that arrangement is wrong in an ordinary way — every chat anyone has ever used
puts its input *under* the transcript, because what you write next is a reply to what is already
there. A search bar floating over a conversation is a control for a job you already finished.

So the composer stands in two places rather than existing twice. There is still one
`OmiTextEditor`, one `ChatProvider` draft, one caret claim and one send (INV-6); this value is
the entire difference between the two, and it is here so the arithmetic below can reserve room
for the composer wherever it actually is.

## enum `QueryShellSubmit : Equatable, Sendable`

What a key press resolves to. **There is only one thing a key does on this surface now.**

This used to be a choice between two, and the choice was the mistake. The surface offered `⏎
Search` and `⌘⏎ Ask` as two buttons and two keys, so the reader had to decide which of two modes
they were in before they could press anything — and one of the two was not a decision at all:
**typing already filters the list in place**, live, as each character lands. A key that commits
to a filter the panel has already applied is a button for a job that finished while you were
reaching for it.

So searching stopped being a control. `⏎` sends, in both placements, and nothing has to be
chosen. `⌘⏎` still sends — it is the `keyboardShortcut` on the same button, kept for the muscle
memory it built — but it is no longer advertised, because it is now the harder of two identical
routes.

## struct `QueryShellSubmission : Equatable, Sendable`

**One submit, resolved once — including what the field is left holding.**

The text is a *message*, and a composer that keeps the message it just sent is a composer you
have to empty by hand before you can write the next one: the `Ask Omi` placeholder was
unreachable, a second `⏎` re-sent the question verbatim, and emptying the field to type a
follow-up used to throw the whole conversation away because an empty field was read as "take me
back to the list".

So the field is emptied by the *send*, and nothing else reads emptiness as an instruction. `esc`
and `‹ Results` in the panel header are the two ways out of a conversation.

**While you are on the list the same string is also a filter** — but it filters as you type, so
no key has to say so. The one thing `⏎` can mean is therefore the same thing in both placements,
which is why there is no longer a `commandHeld` to disambiguate.

## struct `QueryShellSendLedger : Equatable, Sendable`

**The submit/retry ledger for the query shell's single send path.** The view
delegates every send decision here so the exactly-once question accounting
the rating prompt depends on is executable in tests, not view-private glue:
a resolved submit counts as one asked question and remembers itself for
`Try again`; a retry re-sends that SAME question and never counts again.

### `planSubmit(_ question: String?, providerBusy: Bool = false)`

A resolved submission — the one place a NEW question enters the send path.
A busy provider yields no plan at all: Return during an active send would
be rejected by ChatProvider anyway, so it must neither dispatch nor count
(nor overwrite the question 'Try again' would re-send). Planning mutates
nothing — only `recordAccepted` commits state, so a send ChatProvider
rejects asynchronously leaves the ledger exactly as it was.

An empty question is a resolved attachment-only send, not a blank field:
`QueryShellSubmission` already turned a bare empty composer into no
question at all, so it is admitted and counts like any other.

### `planRetry()`

`Try again` on a failed turn: the same logical question, so it keeps the
analytics event but never re-counts toward the rating prompt.

## struct `Plan : Equatable, Sendable`

## enum `QueryShellRoute : Equatable, CaseIterable, Sendable`

**Every way out of Home, as a value.** Home shows rows it does not own: a conversation, a memory,
a screen, and now the graph over all of them. Each of those has an established page that owns
editing, search, folders, starring and the rest, and INV-NAV-1 is the rule that Home routes to
that page instead of growing a smaller copy of it here.

It is a value because the rule is otherwise four separate two-line functions in a `body`, and
"does this control still land on the real page" is then a claim nothing checks. `Brain Map ›` in
the panel header is the fourth of these and the newest, so it is the one most likely to drift into
rendering an atlas inside Home's panel — which would be the reduced copy the invariant forbids.

## enum `QueryShellCount`

The one sentence in the panel's top-right corner.

It has two jobs and they are not the same sentence: at rest it says how much Omi is holding, and
under a filter it says how much of that survived the filter. Collapsing them into one string is how
a search surface ends up claiming "0 moments captured" the moment you type a letter.

**Every one of them names its scope, because there is a second counter on this page.** Home shows
two numbers about 200 pt apart: the hour rail on the left counts *one day* of screen capture, and
this corner counts the *whole account*. The reader looked at a large `0` beside `798 so far ·
still counting` and asked what each one was supposed to be — as written, neither said.

This is the second attempt at that. The first gave the two counters different **nouns** (screen
moments vs moments), which shipped and did not work: a different noun does not tell you that one
covers a day and the other covers everything. The missing words were never nouns — they were
"today" and "everything", so the scope is now stated outright in every branch. The rail says its
own half.

## enum `QueryShellLayout`

Every number the surface is laid out from.
