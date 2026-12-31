# `episode.dart`

<small>`backend/schema/episode.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/schema/episode.dart)</small>

## class `EpisodePoint`

One point of a composed moment, with optional supporting specifics under it.

## class `EpisodeMoment`

One stretch of speech inside an episode's conversation, with Omi's short heading for it.

## enum `EpisodeItemStatus`

## class `EpisodeItem`

A task or reminder Omi heard while the episode was live. Provisional: it is not in Tasks until
the conversation's own processing saves it ([EpisodeItemStatus.kept]).

## class `Episode`

An occasion of the day (a meeting, a dinner, a work session) over the conversations that make
it up. The server's overlay: no conversation is changed by it.

## class `EpisodeRead`

A read of the episodes API: whether this server serves episodes at all, and the episode.

## class `EpisodePageRead`
