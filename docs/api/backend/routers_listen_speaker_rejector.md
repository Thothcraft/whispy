# `routers.listen.speaker_rejector`

<small>`routers/listen/speaker_rejector.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/speaker_rejector.py)</small>

Generation-bounded clear-rejection history protects ordinary FIFO work.

## class `RejectorHistory`

### `__init__(self, matcher: Any) -> None`

### `proven(self, voice: int) -> bool`

### `comparison(self, voice: int, decision: Optional[SpeakerMatchDecision], evidence_seconds: float) -> None`

### `retained_recovery_decisions(self, voices: Mapping[int, int]) -> set[int]`

### `recovery_denial(self, voice: int) -> Optional[str]`

Classify extra-query eligibility without changing scheduling proof.

### `observe_manual(self, receipt: Mapping[str, Any]) -> None`

### `deny_tail(self, voice: int, tokens: float) -> bool`

### `clear(self) -> None`

## Functions

### `clear_reject(decision: Optional[SpeakerMatchDecision], distances: Mapping[str, float]) -> bool`
