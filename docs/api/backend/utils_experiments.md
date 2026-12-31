# `utils.experiments`

<small>`utils/experiments.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/experiments.py)</small>

Randomized assignment for product experiments.

## Why this exists at all

The 2026-08-26 macOS churn cohort found four behavioral "levers" — recording
used, notifications received, chat used — with crude retention risk ratios of
1.9-2.2. Adjusting for week-1 active-day count collapsed every one of them to
roughly 1.05-1.11. The signal was engagement depth; the feature touches were
markers of it.

The general lesson is that at Omi almost any observational comparison between
users who did X and users who did not is dominated by one latent engagement
variable, and eligibility for almost any intervention correlates with it. A
non-randomized rollout therefore produces a real, statistically significant,
and completely meaningless number. Randomization is the only thing that makes
an intervention's effect knowable, so it has to be cheap enough that nobody is
tempted to skip it.

## The two functions that matter

``assigned_variant`` draws deterministically; ``enroll`` persists the draw and
records it in PostHog. Everything else here is support.

## Three decisions worth defending

**Persisted, not recomputed.** The draw is a pure hash, but the *assignment* is
a Firestore document. A pure hash silently re-randomizes the whole population
if anyone edits the salt, and — decisively for time-windowed experiments — it
cannot reconstruct a roster at all when eligibility is a property of a moment
("72-96h after signup, has not returned"). That predicate is false before the
window and false after it, so there is no later state to re-derive it from. One
document per enrolled user also makes a retried batch job idempotent for free.

**Both arms are enrolled through the same code path at the same moment.** The
classic way to ruin an experiment is to build the roster from something only
the treatment group does — an exposure event, an email open, a flag evaluation.
The holdout then never appears and silently leaves the denominator. Here,
enrollment happens before treatment is delivered and is identical for both
arms, so the control group's existence never depends on the user doing
anything. For an email experiment this is not a nicety: a holdout user may
never open the app again, so no client-side mechanism could observe them.

**Analysis is intention-to-treat.** ``enroll`` is the denominator. Delivery
outcomes (sent, bounced, opened) are recorded but are descriptive only.
Conditioning the comparison on opens would re-import the exact latent
engagement confounder this module exists to defeat — openers are the engaged
users — inside a design that had already solved it.

**`ENROLLED_EVENT`** = `'Experiment Enrolled'`

**`CONTROL`** = `'control'`

**`TREATMENT`** = `'treatment'`

**`_BUCKET_RESOLUTION`** = `10000`


## class `Enrollment`

The result of attempting to enroll one user.

Decorators: `dataclass(frozen=True)`

- **`uid`** = `str`
- **`experiment_id`** = `str`
- **`variant`** = `str`
- **`newly_enrolled`** = `bool`

### `is_treatment(self) -> bool`

`@property`

## Functions

### `bucket_of(experiment_id: str, uid: str) -> int`

Deterministic bucket in [0, 10000) for this (experiment, user).

The experiment id **is** the salt. That is deliberate: it means a new
experiment automatically re-randomizes (so a user unlucky in one experiment
is not systematically unlucky in the next), while an existing experiment
can never be accidentally re-randomized by someone editing a separate salt
constant. The corollary is a rule: **never rename a running experiment.**

### `assigned_variant(experiment_id: str, uid: str, *, treatment_share: float = 0.5, arms: Optional[Sequence[ArmSpec]] = None) -> str`

Draw a variant. Pure, deterministic, and side-effect free.

``arms`` is the multi-arm form: an ordered list of ``(name, weight)``
pairs (e.g. ``(('control', 1), ('memory_v1', 1))``). Without it the
legacy binary ``control``/``treatment`` draw via ``treatment_share`` is
used unchanged — running experiments (EXP-001) must keep drawing the
exact variants they always have.

### `existing_assignment(experiment_id: str, uid: str, *, firestore_client: Any | None = None) -> Optional[Mapping[str, Any]]`

### `enroll(*, experiment_id: str, uid: str, treatment_share: float = 0.5, arms: Optional[Sequence[ArmSpec]] = None, eligibility: Optional[Mapping[str, Any]] = None, source: str = '', firestore_client: Any | None = None) -> Optional[Enrollment]`

Assign ``uid`` to an arm, persist it, and record it in PostHog.

Idempotent: a user already enrolled keeps their original variant and the
returned ``Enrollment`` has ``newly_enrolled == False``. Callers use that
flag to avoid re-delivering treatment on a job retry.

Returns None when the assignment could not be persisted. That is a **hard
failure and the caller must not deliver treatment** — an undelivered
treatment is a lost data point, but a delivered-and-unrecorded treatment
silently corrupts the control arm for the life of the experiment.

The eligibility snapshot is stored because the predicate is expected to
change over an experiment's life; without it, a later analyst cannot tell
which rule admitted any given user.

### `record_delivery(*, experiment_id: str, uid: str, outcome: str, detail: Optional[Mapping[str, Any]] = None, firestore_client: Any | None = None) -> None`

Attach a delivery outcome to an existing assignment.

Descriptive only — never a filter in the confirmatory analysis. See the
intention-to-treat note in the module docstring.

### `enrollment_counts(experiment_id: str, *, variants: Sequence[str] = (CONTROL, TREATMENT), firestore_client: Any | None = None) -> dict[str, int]`

Per-arm enrollment counts, for operational monitoring only.

Deliberately **not** an outcome query. Reading outcomes on demand is how
peeking starts; outcomes are read on the pre-registered readout dates
through the analysis query, not from here.

## Internal functions

### `_normalized_arms(arms: Sequence[ArmSpec]) -> list[tuple[str, int]]`

Validate an ordered arm list and return ``(name, bucket_bound)`` pairs.

The bound is the exclusive upper bucket for the arm on [0, 10000),
cumulative in list order. Integer bounds keep the draw exact and stable:
the same ordered registry always partitions the same buckets, so adding a
third arm later is a registry change, not a new enroll path.

### `_assignment_ref(client: Any, experiment_id: str, uid: str) -> Any`
