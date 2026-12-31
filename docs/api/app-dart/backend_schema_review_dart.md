# `review.dart`

<small>`backend/schema/review.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/schema/review.dart)</small>

## enum `ReviewItemKind`

## enum `EntityType`

## class `EntityRef`

### `fromJson(Map<String, dynamic> json)`

## class `PersonRef`

### `fromJson(Map<String, dynamic> json)`

## class `EntitySummary`

### `fromJson(Map<String, dynamic>? json)`

## class `Evidence`

### `fromJson(Map<String, dynamic>? json)`

## class `TranscriptLine`

### `fromJson(Map<String, dynamic> json)`

## class `SpeakerItem`

### `fromJson(Map<String, dynamic>? json)`

## class `TaskItem`

### `fromJson(Map<String, dynamic>? json)`

## class `SamePersonItem`

### `fromJson(Map<String, dynamic>? json)`

## class `SpellingContextSegment`

## class `SpellingContext`

### `fromJson(Map<String, dynamic>? json)`

## class `SpellingItem`

### `fromJson(Map<String, dynamic>? json)`

## class `AgentProposalItem`

A change Dream proposes but does not apply on its own (closing a task, merging people or
memories, editing a memory or an entity summary). Accepting applies it through the undoable
journal; dismissing stops it from being proposed again.

### `fromJson(Map<String, dynamic>? json)`

## class `ReviewItem`

### `fromJson(Map<String, dynamic> json)`

An item whose kind-specific payload is missing cannot be answered, so it is not shown.

## class `ReviewItemsResponse`

## enum `TaskDismissReason`

## class `ReviewAnswer`

One answer; exactly one kind-specific part is set, or [notSure].

### `toJson(ReviewItemKind kind)`

## enum `ReviewChangeKind`

## class `ReviewChangeRef`

## class `ReviewChangeOccurrence`

One place a change landed: the edited span with the speech around it.

## class `ReviewChangeDiff`

The server-extracted change itself: what the text was, what it is now, and where. Every field
is optional; journal rows written before the diff existed simply omit it.

### `fromJson(Map<String, dynamic>? json)`

## class `ReviewChange`

### `fromJson(Map<String, dynamic> json)`

## class `ReviewChangesPage`

## enum `FactSourceKind`

## class `Fact`

### `fromJson(Map<String, dynamic> json)`

## class `TaskRef`

### `fromJson(Map<String, dynamic> json)`

## class `ConversationRef`

### `fromJson(Map<String, dynamic> json)`

## class `EntityPageData`

### `fromJson(Map<String, dynamic> json)`

## Functions

### `_kind(Object? v) => switch (v)`

### `entityTypeFromWire(Object? v) => switch (v)`

### `_changeKind(Object? v) => switch (v)`
