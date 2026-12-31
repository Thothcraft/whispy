# `utils.stt.recovery_state`

<small>`utils/stt/recovery_state.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/recovery_state.py)</small>

Session-scoped live recovery episode state; exactly one per ListenReceiver.

The controller is the single authority on recovery lifecycle and dial
accounting. A provider death opens one wall-clock episode; every real
dial, the paced prefix replay, and the recovery proof must complete
inside it. Proof is the first nonempty successor transcript, or — for an
adopted but silent successor — RECOVERY_HEALTHY_CONNECTED_SECONDS of
connected dwell observed after adoption. Socket acceptance alone never
clears the deadline. A successor dying before proof shares the episode;
one dying after release opens a fresh episode, bounded per session by
MAX_RECOVERY_EPISODES.
Target identities are kept in memory only — never endpoint or user labels.

**`RECOVERY_EPISODE_SECONDS`** = `60.0`

**`RECOVERY_DIAL_SECONDS`** = `5.0`

**`RECOVERY_HEALTHY_CONNECTED_SECONDS`** = `5.0`

**`MAX_RECOVERY_TARGETS`** = `MAX_REGISTRY_TARGETS + 4`

**`MAX_RECOVERY_EPISODES`** = `20`


## class `RecoveryState(str, Enum)`

- **`serving`** = `'serving'`
- **`provider_died`** = `'provider_died'`
- **`recovering`** = `'recovering'`
- **`replaying`** = `'replaying'`
- **`recovered`** = `'recovered'`
- **`exhausted`** = `'exhausted'`
- **`client_leaving`** = `'client_leaving'`

## class `LiveRecoveryController`

### `__init__(self, host: Any, clock: Callable[[], float] | None = None) -> None`

### `mark_client_leaving(self) -> None`

### `client_has_left(self) -> bool`

Latch departure on explicit owner evidence only — never socket flags.

### `begin(self, source_socket: Any = None, family: str | None = None) -> None`

A provider death opens (or continues) one bounded recovery episode.

### `set_candidate(self, token: Any) -> None`

Bind proof to this candidate before its replay prefix starts.

### `replaying(self) -> None`

### `adopted(self, token: Any = None) -> None`

Frozen prefix written and leg adopted; the deadline still waits on
this candidate's text, or on RECOVERY_HEALTHY_CONNECTED_SECONDS of
connected healthy dwell observed through note_healthy_connection.

### `note_transcript(self, nonempty: bool = True, candidate: Any = None) -> None`

Nonempty text binds to the current candidate only. An unattributed
or retired-candidate callback — even from the same family — never
releases the episode.

### `note_serving_identity(self, identity: str) -> None`

Record which configured identity the session currently serves.

Called by the owner at adoption. Proof-time ledger release credits the
identity the session actually holds; an unattributed adoption (no
reservation seam fired) must not erase the ledger, so it stays None.

### `note_healthy_connection(self, candidate: Any = None) -> None`

The owner observed the current candidate's socket alive.

An adopted successor that stays connected for the healthy dwell
satisfies the episode's lifecycle proof: the deadline releases to
``recovered`` without transcript text. It is lifecycle proof only —
not transcript or availability evidence — so it never synthesizes
``note_transcript``, emits no provider-health observation, and never
settles a pending leg outcome; those still need real emitted text
(or the owner's own terminal settlement). No dwell is credited
before adoption, and a stale candidate's health never releases.

### `exhaust(self) -> None`

### `exhausted(self) -> bool`

`@property`

### `now(self) -> float`

### `deadline(self) -> float | None`

`@property`

### `remaining(self) -> float | None`

### `episode_expired(self) -> bool`

### `dial_budget(self) -> float`

Per-dial bound: the smaller of the fixed dial cap and episode left.

### `grant_soniox_reentry(self, identity: str) -> bool`

Grant at most one repeat dial per session (Soniox rescue/reconnect).
Granting the same still-unused identity is idempotent; a different
identity, or any grant once a repeat has been consumed, is refused.
Granting never resets the episode deadline.

### `grant_transient_retry(self, identity: str) -> bool`

One same-target redial per identity per session, separate from the
Soniox rescue re-entry so a retry cannot consume that slot.

### `is_retry_dial(self, identity: str) -> bool`

Whether the next reservation of ``identity`` spends its retry slot.

### `note_retry_jitter(self, identity: str, seconds: float) -> None`

Delay the next dial of a same-target retry (one pending per identity).

### `take_retry_jitter(self, identity: str) -> float`

### `grant_cheap_reentry(self, identity: str) -> bool`

One lease-expiry failback, independent of transient Soniox rescue.

### `mark_attempted(self, identity: str) -> None`

Record a real dial whose reservation happened outside the seam
(e.g. a test harness socket factory that bypasses the chain).

### `admission_open(self) -> bool`

Whether any further dial is possible: budget left or a granted,
unused transient re-entry remains.

### `can_attempt(self, identity: str) -> bool`

### `reserve(self, identity: str, successor: str | None = None) -> bool`

Count a real connection once, just before it is dialed. A target's
second dial is refused except one granted transient re-entry or the
single bounded no-text lease failback to Parakeet.

**Internal methods**

### `_latch_leaving(self) -> bool`

### `_release(self) -> None`

### `_release_ledger_on_proof(self) -> None`

A proven recovery rebases per-session recovery accounting.

The dial ledger and its guards exist to bound one recovery episode —
how many candidates one death may burn. A successor that answered the
proof (real text, or the healthy connected dwell) ended that episode:
keeping its identity in the ledger turns the next ordinary provider
death into instant exhaustion while every provider is healthy. Drop
every paid-for identity except the one now serving; episode count
stays, so a pathological churn loop still meets the session cap.

### `_retry_available(self, identity: str) -> bool`

### `_cheap_reentry_available(self, identity: str) -> bool`

### `_blocked(self) -> bool`

## Internal functions

### `_now() -> float`
