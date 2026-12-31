# `utils.owner_voice_evidence`

<small>`utils/owner_voice_evidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/owner_voice_evidence.py)</small>

Receipt authority and reversible owner contributions; no storage or embedding clients.

## Functions

### `pool_owner_vectors(vectors: Sequence[Sequence[float]]) -> list[float]`

### `authorized_owner_segments(conversation: Mapping[str, Any], segment_ids: Sequence[str], *, card_generation: Optional[int] = None) -> list[str]`

A card grants teaching only to its exact decision, never a later opt-out.

### `owner_base(data: Mapping[str, Any]) -> Any`

A fresh explicit enrollment supersedes the saved base, not vice versa.

### `retract_owner_contributions(data: Mapping[str, Any], conversation_ids: Sequence[str], segment_ids: Sequence[str], now: datetime) -> dict[str, Any]`

Retire intersecting contributions atomically with every explicit edit.

Legacy confirmations have conversation provenance only: conservatively retire
the source conversation on correction — including a merged-away donor when the
edit landed on its redirect target. Other conversations and the explicit
enrollment base survive. No migration or provider inference is required.

## Internal functions

### `_as_utc(value: Any) -> Optional[datetime]`
