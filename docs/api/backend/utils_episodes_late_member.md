# `utils.episodes.late_member`

<small>`utils/episodes/late_member.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/late_member.py)</small>

Re-arm closed notes at attach, including when finalization is memoized.

Membership remains owned by the timeline transaction. This post-attach signal
only uses the existing composer; late episodes defer to open/grace recovery.

## Functions

### `joined(uid: str, conversation_id: str, row: Mapping[str, Any], episode: Mapping[str, Any] | None, c: Any) -> None`

Fail-open: a live or uncomposed episode is left to its own close-time compose.
