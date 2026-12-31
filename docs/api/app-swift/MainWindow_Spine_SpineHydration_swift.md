# `SpineHydration.swift`

<small>`MainWindow/Spine/SpineHydration.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Spine/SpineHydration.swift)</small>

## enum `SpineCorpusState : Equatable, Sendable`

How much of the account the spine is currently made of.

The panel has to be able to say this out loud. A spine holding one page of a thousand
conversations while showing no footer at all — which is what a filtered spine used to do — is a
surface that answers "is that everything?" with a confident, wrong yes.

## enum `SpineFoot : Equatable, Sendable`

The end of the list, as a value.

**Read the signature of `resolve` before the body: there is no filter in it.** The defect this
replaces was a footer gated on `!request.isFiltering`, which withdrew the only thing on screen
admitting the account went further back — precisely when the unloaded pages mattered most. A
filtered spine and an unfiltered one now report the same corpus, because the corpus is the same
corpus, and a parameter that is absent cannot be reintroduced by accident.

## struct `SpinePageSource`

One of the spine's paged sources, reduced to the four questions hydration asks.

Closures rather than a protocol so this file depends on neither `AppState` nor
`MemoriesViewModel`: the loop is then a value a test can drive against a fake corpus without a
network, a database or a view.

## class `SpineHydrator : ObservableObject`

### `start(conversations: SpinePageSource, memories: SpinePageSource)`

Begin hydration behind the already-painted spine.

Idempotent: the stream re-evaluates its body constantly, and a second call must not start a
second loop paging the same cursors.

### `resume()`

Pick the corpus back up if a store has grown a cursor since the last run finished.

Necessary because a completed hydration is not permanent: the Memories page's activation
refresh re-requests its whole loaded window and the backend clamps that request, which
replaces a hydrated list with the clamped page and reopens `hasMore`. Without this, visiting
Memories and coming back would silently shorten the spine for the rest of the session.

### `retry()`

Explicitly try an abandoned corpus again after the person asks for earlier days.

Automatic `resume()` deliberately refuses to revive an abandoned source: otherwise every
store update and every keystroke would turn a broken endpoint into another request. A direct
click is different evidence. It is permission to spend one more bounded hydration run, across
every source rather than one conversation page, and to show progress immediately.

### `stop()`

Stop paging. Leaves the state describing what actually landed.

### `hydrate(_ sources: [SpinePageSource])`

The loop itself, exposed so a test can await it rather than poll a background task.

- Parameter sources: conversations first — see `sources`.
