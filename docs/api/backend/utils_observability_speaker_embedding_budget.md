# `utils.observability.speaker_embedding_budget`

<small>`utils/observability/speaker_embedding_budget.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/speaker_embedding_budget.py)</small>

Closed-label live query admission and extraction counters (never user IDs).

**`BUDGET_EXITS`** = `_counter('omi_speaker_id_budget_exits_total', 'Blocked live query detections by exclusive admission cap', 'cap')`

**`BUDGET_VOICES`** = `_counter('omi_speaker_id_budget_voices_total', 'First blocked detection per voice and matcher generation, by first cap',`

**`BUDGET_SOCKETS`** = `_counter('omi_speaker_id_budget_sockets_total', 'First blocked detection per socket lifetime, by first cap', 'cap')`

**`EMBEDDING_ATTEMPTS`** = `_counter('omi_speaker_id_embedding_attempts_total', 'Live query reservations and extraction completions', 'outcome')`

**`REJECTOR_DEMOTIONS`** = `_counter('omi_speaker_id_rejector_demotions_total', 'Proven-rejector pending entries deferred or provider updates coales`

**`REJECTOR_TAIL_DENIALS`** = `_counter('omi_speaker_id_rejector_tail_denials_total', 'Proven-rejector reservations denied to preserve the socket tail'`

**`RECOVERY_GRANTS`** = `_counter('omi_speaker_id_recovery_tranches_total', 'Fresh PCM recovery allowance grants per voice generation', 'tranche'`

**`RECOVERY_ACCEPTANCES`** = `_counter('omi_speaker_id_recovery_acceptances_total', 'First automatic acceptance per voice generation after successful `

**`RECOVERY_DENIALS`** = `_counter('omi_speaker_id_recovery_denials_total', 'Recovery grants or extra reservations refused by voice eligibility', `

**`PCM_WINDOWS_RESTORED`** = `_counter('omi_speaker_id_pcm_windows_restored_total', 'Candidate query windows reaching their physical minimum only afte`


## Internal functions

### `_counter(name: str, description: str, label: str) -> Counter`
