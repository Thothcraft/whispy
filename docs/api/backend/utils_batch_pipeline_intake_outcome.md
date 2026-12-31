# `utils.batch_pipeline.intake_outcome`

<small>`utils/batch_pipeline/intake_outcome.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/intake_outcome.py)</small>

Per-upload batch intake routing outcome at the v2 sync admission seam.

One upload request resolves to exactly one outcome when a fresh batch routing
decision is made for it: the upload lands on batch, or a fresh exclusion
(heavy-owner load, language) or the ramp cohort decision sends it to legacy.
Uploads that follow a prior durable owner (a legacy record owner, a legacy
content receipt, a final-pass owner, the live-record provider escape) carry no
fresh decision and are counted by ``omi_legacy_sync_admissions_total`` instead.

**`OUTCOMES`** = `reason_values(BatchIntakeOutcome)`

**`INTAKE_OUTCOMES`** = `Counter('omi_batch_intake_outcome_total', 'Batch intake routing outcome per v2 sync upload request', ('outcome',))`


## class `IntakeRouteEvidence`

Fresh admission decisions observed while routing one upload request.

The router owns one instance per request and passes it down as ``evidence``;
each decision module marks only the decision it itself made. ``batch``
counts an upload only when this request admitted fresh work into batch
intake (``batch_accepted``): a re-ACK of prior batch custody, a fence or
unavailable response, and a rehomed final-pass owner
(``final_pass_owner_followed``) are follow-ons, not fresh admissions.

Decorators: `dataclass`

- **`heavy_owner_excluded`** = `bool`
- **`language_excluded`** = `bool`
- **`batch_accepted`** = `bool`
- **`final_pass_owner_followed`** = `bool`

## Functions

### `record_upload_outcome(outcome: BatchIntakeOutcome | str) -> None`

Count one outcome; a non-member folds to ``unknown`` under the reason alert.

### `legacy_landing_outcome(evidence: IntakeRouteEvidence, *, candidate_batch_enabled: bool) -> BatchIntakeOutcome | None`

Outcome for an upload landing on a legacy job, or None outside the set.

An upload that followed a final-pass owner has no fresh decision on either
landing (Luna r2: a recording session can resolve to a final-pass
conversation only after the ramp already marked its exclusion). Otherwise
heavy-owner exclusion outranks language: it is decided first in the request
(the ramp runs before record routing), so while both exclusions hold the
upload stays legacy whichever language toggle moves. ``not_cohort`` is the
cohort decision itself (the candidate policy never enabled batch).
