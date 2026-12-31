# `episode_moments_section.dart`

<small>`pages/episodes/episode_moments_section.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/episodes/episode_moments_section.dart)</small>

## class `EpisodeMomentsSection extends StatefulWidget`

A finished conversation's Moments: the stretches of speech its episode was made of, collapsed
under one row. Shown only when the episode had more than one moment, so a one-moment episode
reads exactly like today's conversation page. [onOpenConversation] opens a moment recorded in
another conversation of the same episode.

## class `_EpisodeMomentsSectionState extends State<EpisodeMomentsSection>`

### `initState()`

### `didUpdateWidget(covariant EpisodeMomentsSection oldWidget)`

### `build(BuildContext context)`

## class `EpisodeMomentsList extends StatelessWidget`

The collapsible Moments card itself, separated from its data source for tests and renders.

### `build(BuildContext context)`

### `_row(BuildContext context, EpisodeMoment moment)`
