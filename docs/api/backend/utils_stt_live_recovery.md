# `utils.stt.live_recovery`

<small>`utils/stt/live_recovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/live_recovery.py)</small>

Bounded re-eligibility for a previously used live rescue provider.

**`SESSION_LOCAL_DEATHS`** = `frozenset({'replay_ring_overflow'})`


## Functions

### `note_session_local_exclusion(receiver: Any, dead_provider: str | None, reason: str) -> None`

Remember an exclusion that only a session-local death justified.

The replacement must still differ from the leg that just overflowed, so the
exclusion stands for this selection. Any later provider-evidence death of
the same family keeps it excluded.

### `release_session_local_exclusions(receiver: Any, serving_family: str) -> None`

Re-admit families excluded only by replay overflow once a successor serves.

Without this, a healthy Soniox leg that overflowed its replay ring stayed
excluded for the whole session, so the successor's next ordinary death
found no candidate and exhausted (prod 2026-10-20: about 40 per 10 min,
logged as selection soniox->unavailable). The recovery controller's dial
ledger still bounds re-dials within an unproven episode.

### `allow_healthy_soniox_rescue(receiver: Any, *, managed: bool) -> None`

One extra transport recovery on a currently healthy last rescue leg.

### `allow_same_target_retry(receiver: Any, dead_provider: str | None, reason: str, *, managed: bool) -> bool`

Re-admit the leg that just died once, when it died at the transport
before its first text and its target is neither benched nor circuit-open.

The retry is one per family per session (shared with the Soniox rescue),
takes the controller's per-identity retry slot (never the rescue
re-entry), and is dialed after a short jitter (see _attempt_dial).

### `select_live_replacement(receiver: Any, dead_provider: str | None, select: Callable[..., tuple[Any, Any, Any]], *, managed: bool) -> tuple[Any, Any, Any]`

Walk the remaining permitted candidates inside the recovery episode.

## Internal functions

### `_router_active(managed: bool, receiver: Any) -> bool`

Router-on eligibility for the rebuild cap; malformed rollout percent
must not abort legacy failover — it degrades to the router-off cap.

### `_select_live_replacement_legacy(receiver: Any, dead_provider: str | None, select: Callable[..., tuple[Any, Any, Any]], *, managed: bool) -> tuple[Any, Any, Any]`

Bound rebuild attempts separately from provider exclusions before selecting.
