# `utils.stt.replay_capture_accounting`

<small>`utils/stt/replay_capture_accounting.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/replay_capture_accounting.py)</small>

Accepted-send bookkeeping for raw legacy replay, before live-tail adoption.

## class `ObservedReplaySocket`

Delegate transport admission unchanged; register only observed accepted PCM.

Managed legs already account for their own gated/replayed bytes. This wrapper
is only for raw replacements, whose prefix previously bypassed bookkeeping.
It deliberately bypasses VAD: replay chunks carry their original admission.

### `__init__(self, raw: Any, epoch: ProviderEpochTranslator)`

### `__getattr__(self, name: str) -> Any`

### `send(self, data: bytes, start_sample: int | None = None) -> bool`

### `replay_send(self, data: bytes, start_sample: int) -> bool`

**Internal methods**

### `_record(self, accepted: bool, data: bytes, start: int | None) -> None`

## Functions

### `record_replay_sends(raw: Any, epoch: ProviderEpochTranslator | None) -> Any`

Default-off; managed legs and absent clocks keep their exact send path.

### `note_observed_spans(epoch: ProviderEpochTranslator, spans: Sequence[tuple[int, int]], send_path: str) -> None`

An admission cannot grant capture proof beyond receiver-observed samples.
