# `conversation_summary_selection.dart`

<small>`pages/conversation_detail/conversation_summary_selection.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/conversation_summary_selection.dart)</small>

## enum `ConversationSummaryKind`

The one summary body a conversation detail surface should render or export.

[appId] is optional metadata. [resultIndex] is the identity for an app
result, including legacy results whose app id is null; a null app id alone
must never be used to decide that a result is first-party content.

## class `ConversationSummarySelection`

### `canEdit(ServerConversation conversation)`

Whether this selection can still be edited safely against [conversation].

App results are addressed by app id by the current mutation API, so the
selected id must be unique and the indexed result must still be the same
result captured at edit start. Non-app selections must still be the
conversation's current primary selection as well, preventing a stale
overview edit from overwriting a newly selected app result.

### `select(ServerConversation conversation)`

Select the first usable app output, then the compatibility overview, then
the deterministic section projection. A generated overview that is
exactly that projection is represented by sections to avoid mounting the
same Markdown twice.

### `available(ServerConversation conversation)`

Every summary [conversation] holds: Omi's own first (when it has one), then each non-empty
app result in server order — except results that share a source identity: duplicate app ids
are valid read-only data, but sibling chips with the same `sourceKey` would both look
selected and the second could never be resolved by key, so only the first is offered (the
freshest result once the reprocess contract lands it first). Legacy results without an app
id keep their per-result keys and stay individually viewable.

### `firstParty(ServerConversation conversation)`

Omi's own summary: the compatibility overview or the section projection, else empty.

### `_appResult(ServerConversation conversation, int index)`

### `renderSections(List<Section> sections)`

The canonical Markdown projection of structured sections.

Heading-only sections are intentionally ignored: a heading without a
body is not useful summary content and must not make an otherwise empty
summary look populated.
