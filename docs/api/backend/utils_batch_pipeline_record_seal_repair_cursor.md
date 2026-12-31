# `utils.batch_pipeline.record_seal_repair_cursor`

<small>`utils/batch_pipeline/record_seal_repair_cursor.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/record_seal_repair_cursor.py)</small>

Private maintenance frontier; no plaintext identities in durable state/logs.

**`PURPOSE`** = `b'record-seal-repair-cursor-v1'`


## class `RepairCursor`

### `__init__(self, client, secret, *, jobs = False, urgent = False, backlog = False, partition = (0, 1))`

### `read(self, budget)`

### `write(self, cursor, budget)`
