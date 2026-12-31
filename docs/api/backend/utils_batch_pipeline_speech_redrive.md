# `utils.batch_pipeline.speech_redrive`

<small>`utils/batch_pipeline/speech_redrive.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/speech_redrive.py)</small>

One explicit operator-paid epoch, with create-only output reconciliation.

## Functions

### `speech_preflight(job, artifacts, uid, *, independent, repair, protocol, now, expected_recovery)`

All local refusals precede creating or renewing a paid intent.

### `redrive_one(store, artifacts, sid, uid, plan_digest, expected_recovery, *, server_flags, silent = False, clock = time.time, stt = transcribe, gpu_padded_retry_empty = False, independent_stt = second_transcribe, independent_language = False, repair = False, ordinary_empty_independent = False, retry_failed = False)`

One explicit retry after a caught provider failure; uncertain process loss holds.

`repair` is the explicit lead-7fa3d2 language-guard words repair: one
Modulate call per unit (paid epoch 4) under bound worker VAD evidence. It
never consults or bypasses the spent independent (Soniox) attempt.

`server_flags` is required: the serving role's live settings for a unit with
no stored recovery part, or None to refuse that unit ('policy_unpinned').
This operator process's own environment is never pinned.

### `prepared_independent_one(store, artifacts, sid, uid, max_seconds, *, server_flags, clock = time.time, independent_stt = second_transcribe)`

Operator take-over of a sealed epoch-1 intent, with one bounded failed-call retry.

Only this path may admit a language-guarded unit above the global 60s
independent bound, and only up to ``max_seconds`` for ids the sealed plan
froze. The initial epoch-1 token fence (``RecoveryStore.start``) remains the
paid-intent CAS. A caught provider failure may explicitly rotate that token
once while retaining its receipt; a running/uncertain or spent intent never
retries. Custody is preserved and nothing is deleted. A duration-limit refusal already
settled without ever starting the intent is admitted through the mirrored
``RecoveryStore.start_duration_limited``; a spent intent never reopens. The
sealed cohort file and the lead's approved plan sha are the audit trail;
the receipts record the spend itself. An empty or failed answer settles
``failed_held`` through the same Soniox receipts as the runtime independent
route; it never fabricates the unattempted Modulate receipt that the
independent silence contract requires, so a guarded take-over cannot
settle silence.
