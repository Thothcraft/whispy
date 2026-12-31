# `review_parts.dart`

<small>`pages/review/widgets/review_parts.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/review/widgets/review_parts.dart)</small>

## class `ReviewKindBadge extends StatelessWidget`

A 40pt circle holding a kind's icon, used where a card has no play button.

### `build(BuildContext context)`

## class `ReviewPlayButton extends StatelessWidget`

The white play / stop circle that plays a speaker clip in place.

### `build(BuildContext context)`

## class `ReviewAnswerPill extends StatelessWidget`

A quick-answer capsule on a card (44pt tall). [primary] fills it with the accent.

### `build(BuildContext context)`

## class `ReviewLinkChip extends StatelessWidget`

A small tappable chip that leads to a person, organization, project or conversation.

### `build(BuildContext context)`

## class `EntityInitialAvatar extends StatelessWidget`

An initial avatar: a circle for a person, a rounded square for an organization.

### `build(BuildContext context)`

## class `ReviewSectionLabel extends StatelessWidget`

A grey upper-case section label above a group on a page.

### `build(BuildContext context)`

## class `ReviewSpellingContext extends StatelessWidget`

The bounded, server-projected speech surrounding a spelling question.

### `build(BuildContext buildContext)`

### `_speech(SpellingContextSegment segment, bool main)`

## Functions

### `reviewQuestion(BuildContext context, ReviewItem item)`

The one-line question for [item], worded on the client so it follows the app language.

### `_proposalQuestion(BuildContext context, AgentProposalItem proposal)`

### `reviewKindIcon(ReviewItemKind kind) => switch (kind)`

### `entityIcon(EntityType type) => switch (type)`
