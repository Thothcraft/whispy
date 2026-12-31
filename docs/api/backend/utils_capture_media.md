# `utils.capture.media`

<small>`utils/capture/media.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/capture/media.py)</small>

Bounded foreground screen evidence for media; never infer it from transcript topics.

**`MAX_SCREEN_ROWS`** = `80`

**`MAX_OBSERVATION_SECONDS`** = `60`

**`MIN_MEDIA_SHARE`** = `0.5`

**`_MEDIA_APPS`** = `frozenset(('youtube', 'netflix', 'vlc', 'iina', 'quicktime player', 'tv', 'apple tv', 'podcasts', 'apple podcasts', 'spo`

**`_MEDIA_SUFFIX`** = `re.compile('\\s*[-–—|]\\s*(?:youtube|netflix|vimeo|coursera|udemy)\\s*$', re.I)`

**`_WATCH_URL`** = `re.compile('https?://(?:www\\.)?(?:youtube\\.com/watch\\?|youtu\\.be/|netflix\\.com/watch/|vimeo\\.com/\\d)', re.I)`

**`_GENERIC_TITLES`** = `frozenset(('youtube', 'netflix', 'home', 'subscriptions', 'search', 'library', 'spotify'))`


## Functions

### `screen_time(value: Any) -> datetime | None`

### `media_playback_signals(rows: Sequence[Mapping[str, Any]], *, started_at: datetime, finished_at: datetime) -> list[BoundarySignal]`

Require media across half the capture, with each snapshot valid for at most 60s.

The next snapshot (including a non-media window) ends an observation. Never
forward-fill an isolated video frame across hours of unrelated speech.

## Internal functions

### `_title(row: Mapping[str, Any]) -> str | None`
