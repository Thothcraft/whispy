# `utils.episodes.compose_wait`

<small>`utils/episodes/compose_wait.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/compose_wait.py)</small>

Affirmative terminal evidence is distinct from an empty transcript still in flight.

**`OBSERVATIONS`** = `'compose_transcript_wait_observations'`


## Functions

### `empty_terminal_result(row: Mapping[str, Any]) -> bool`

The Home noise contract, independent of presentation feature switches.

Summary exhaustion/below-floor decisions alone never settle transcription.
A validated STT-empty receipt must cover the closed audio and current wait
generation; renewed summary debt or a recovered summary receipt wins.
Late speech is evaluated by the normal evidence/fingerprint path.

### `settled_terminal(row: Mapping[str, Any]) -> bool`

### `transcript_anchor(row: Mapping[str, Any]) -> datetime | None`

### `unstamped_audio_wait(row: Mapping[str, Any]) -> bool`

### `member_deadline(row: Mapping[str, Any], episode: Mapping[str, Any], cid: str, due: datetime, now: datetime, observations: dict[str, Any]) -> datetime`

A blocker generation's first observation cannot be renewed by another member.

### `stored_deadline(episode: Mapping[str, Any], legacy: datetime | None) -> datetime | None`

### `observation_updates(observations: Mapping[str, Any], waiting: list[str], now: datetime, *, current: Mapping[str, Any], due: datetime) -> dict[str, Any]`
