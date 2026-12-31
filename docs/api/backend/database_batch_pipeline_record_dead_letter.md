# `database.batch_pipeline_record_dead_letter`

<small>`database/batch_pipeline_record_dead_letter.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_record_dead_letter.py)</small>

Retained record-barrier dead letters: private requeue and aggregate stock.

No audio, conversation, custody or provider operations belong here. The normal
store commit boundary supplies the same privacy fence as record admission.

## Functions

### `requeue_record(store, segment_id, now)`

CAS only our terminal reason back to admission; usable with expiry off.

### `record_dead_letter_stock(client, namespace)`
