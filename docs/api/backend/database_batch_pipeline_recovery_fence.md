# `database.batch_pipeline_recovery_fence`

<small>`database/batch_pipeline_recovery_fence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_recovery_fence.py)</small>

Shared content-owner and privacy CAS for recovery and scheduler re-drives.

Keep this fence independent of recovery orchestration so worker images can
verify held grants without importing the recovery provider/projection stack.

## class `RecoveryFence`

### `__init__(self, store: Any)`

### `checked(self, tx, segment_id, *, allow_completed_silence = False, allow_completed_speech_redrive = False, allow_completed_terminal = False, allow_completed_recovery = False)`
