# `utils.stt.local_send_diagnostics`

<small>`utils/stt/local_send_diagnostics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/local_send_diagnostics.py)</small>

Content-free attribution at the local send boundary; never changes health votes.

**`PROVIDERS`** = `frozenset({'parakeet', 'soniox', 'modulate', 'deepgram'})`

**`PHASES`** = `frozenset({'raw_send', 'raw_refused', 'usage_accounting', 'capture_mapping', 'finalize', 'send_call'})`

**`ERROR_CLASSES`** = `frozenset({'TypeError', 'ValueError', 'AttributeError', 'RuntimeError', 'TimeoutError', 'OSError'})`

**`LOCAL_SEND_FAILURES`** = `Counter('omi_stt_local_send_failures_total', 'Local send boundary failures, including bookkeeping and finalize; not inde`


## Functions

### `bounded_local_send_provider(provider) -> str`

Stable provider label: PROVIDERS member (or enum value) else 'other'.

### `record_local_send_failure(provider, phase, raw, error = None)`

Never retain exception text, PCM, user/session IDs or endpoints.
