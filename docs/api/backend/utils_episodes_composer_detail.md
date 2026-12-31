# `utils.episodes.composer_detail`

<small>`utils/episodes/composer_detail.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/composer_detail.py)</small>

Episode detail budget derived from available speech and recorded duration.

This is a prompt/output bound only. It never becomes a freshness fingerprint.

## Functions

### `detail_budget(members: Sequence[Mapping[str, Any]]) -> tuple[int, str]`

A 4h/30k-word episode targets 2550..3450 words with up to 15 chapters.
