# `ChatInputView.swift`

<small>`MainWindow/Components/ChatInputView.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/ChatInputView.swift)</small>

## enum `ChatComposerLayout`

Reusable chat input field with send button, extracted from ChatPage.
Used by both ChatPage (main chat) and TaskChatPanel (task sidebar chat).

When `isSending` is true:
- Input stays enabled so the user can draft the next message
- The action button remains Stop until the current response ends

Attachment support is opt-in: pass `attachments`, `onAttachmentsAdded`, and
`onAttachmentRemoved` to enable the paperclip button, the staged-files row,
and drag-drop. When omitted (e.g. task-sidebar chat) the input behaves as
before.

## struct `ChatComposerFade : View`

Intentionally transparent: transcript content must not be obscured by a
decorative composer glow.

## extension `View`

### `chatComposerShell(fill: Color = Ink.rowFill)`

Lightweight composer chrome shared by regular and Notch chat.
Keeping the inset equal on every edge avoids the heavy bezel effect.

The stroke is `Ink.separator` — a *dynamic* system colour, which is what lets one modifier
serve two grounds. The main window's composer sits on the light-pinned glass and the Notch's
sits on `NotchGlass.fill` in a `.vibrantDark` view, and a separator resolves correctly in each.
The fixed hairline it replaced only ever suited the dark one.

## struct `ChatInputView : View`

## enum `ChatAttachmentDropHandler`

### `append(_ url: URL)`

### `snapshot()`

## struct `AttachmentPreviewRow : View`

Horizontal row of chip-like previews shown above the input while files are
staged for the next send. Images show their thumbnail; other files show a
document icon + filename. A small "x" removes the chip.

## struct `ChatComposerReferenceRow : View`

Removable source chips staged by a page action. This intentionally shares
the attachment row's placement above the text editor, but keeps references
separate from file uploads so a source selection never enters the upload
pipeline or submits an empty message.

## extension `View`

## struct `ChatModeToggle : View`

## struct `ChatComposerActionStyle : ButtonStyle`

Neutral, tactile chrome shared by the composer's mutually exclusive actions.

### `makeBody(configuration: Configuration)`
