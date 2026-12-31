# `utils.batch_pipeline.no_speech_undo`

<small>`utils/batch_pipeline/no_speech_undo.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/no_speech_undo.py)</small>

Resolve private no-speech receipts and restore without audio or secrets.

Known receipts retain their exact fence. Prepared/unknown receipts first prove
this run's current closed shape, then fence the restore on the read revision.

## Functions

### `undo_no_speech(store, entries, *, ledger, pace = 0.0)`

## Internal functions

### `_snapshot(store, uid, cid)`
