# `database.record_recovery_gate`

<small>`database/record_recovery_gate.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/record_recovery_gate.py)</small>

Park late-audio recovery outside the states understood by old workers.

**`WAITING_STATE`** = `'record_recovery_waiting'`

**`RECHECK_SECONDS`** = `60`


## Functions

### `publication_ready(client, tx, namespace, uid, cid, original_job)`

Read the original publication authorities before exposing runnable work.

### `promote(client, namespace, segment, now)`

CAS once original output is settled; deliberately independent of lease mode.

Old images query record_pending only. They cannot run this parked obligation
during rollback; a current worker resumes promotion even with mode off.
