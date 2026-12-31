# `utils.episodes.moment_render`

<small>`utils/episodes/moment_render.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/moment_render.py)</small>

Shared, owner-safe cluster rendering for episode moments (L3 contract for L4).

## Functions

### `name_segments(segments: Sequence[Mapping[str, Any]], names: Mapping[str, str]) -> list[dict[str, Any]]`

Prepare prompt-only copies using the notes owner gate. Keep this cross-lane signature.

### `render_segments(segments: Sequence[Mapping[str, Any]], *, evidence: Any = None, owner_name: str | None = None) -> tuple[str, int]`

Same voice-key map as notes. No copyable Speaker N:/Owner: dialogue labels.
