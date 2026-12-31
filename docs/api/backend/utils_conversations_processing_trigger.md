# `utils.conversations.processing_trigger`

<small>`utils/conversations/processing_trigger.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/processing_trigger.py)</small>

Why a conversation is being processed, and everything that follows from it.

Callers of ``process_conversation`` name a ``ProcessingTrigger`` and nothing
else about mode. Each trigger's row in ``PROCESSING_MODES`` fixes whether
enrichment runs now, whether it is a reprocess, and whether relevance is
assessed. Independent booleans at call sites let "run now" silently imply
"skip discard" on first-processing paths; one row per reason makes every
combination a reviewed decision.

Stdlib-only: sync intake and several stubbed test harnesses import it.

## class `ProcessingTrigger(str, Enum)`

- **`CAPTURE_END`** = `'capture_end'`
- **`CLIENT_FINALIZE`** = `'client_finalize'`
- **`SYNC_UPDATE`** = `'sync_update'`
- **`FIRST_OPEN`** = `'first_open'`
- **`BACKLOG_CHOICE`** = `'backlog_choice'`
- **`USER_REPROCESS`** = `'user_reprocess'`
- **`MERGE`** = `'merge'`
- **`SMART_MERGE`** = `'smart_merge'`
- **`CAPTURE_GROUP`** = `'capture_group'`
- **`SCREEN_EVIDENCE`** = `'screen_evidence'`
- **`SERVER_RECOVERY`** = `'server_recovery'`
- **`SILENT_BACKFILL`** = `'silent_backfill'`
- **`HISTORICAL_OPEN`** = `'historical_open'`

## class `RelevancePolicy(str, Enum)`

- **`ASSESS`** = `'assess'`
- **`KEEP`** = `'keep'`

## class `ProcessingMode`

Decorators: `dataclass(frozen=True)`

- **`run_now`** = `bool`
- **`reprocess`** = `bool`
- **`relevance`** = `RelevancePolicy`

## Functions

### `is_recovery_trigger(trigger: ProcessingTrigger) -> bool`

### `trigger_for_finalization_job(job: Mapping[str, object]) -> ProcessingTrigger`

The trigger a durable finalization job was enqueued with.

Jobs written before ``processing_trigger`` existed carry only the legacy
``force_process`` bit, which only the client finalize route ever set.
