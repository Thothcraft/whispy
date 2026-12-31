# `server.v1.context_infer`

<small>`server/v1/context_infer.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/v1/context_infer.py)</small>

Brain v1 context inference — OpenAI function-calling estimator.

``POST /v1/context/infer`` feeds per-window physical descriptors plus
per-class calibration statistics to an OpenAI model. The model's only
output channel is the ``submit_context_form`` tool (``tool_choice`` is
forced), so every request deterministically yields one complete,
schema-validated "context layer form": entities, relationships,
evidence, and derived states.

Submission is format-sensitive by construction — the tool arguments
are validated against the same pydantic models (``EntityIn``,
``RelationshipIn``, ``EvidenceIn``, ``StateIn``) and applied through
the same ``apply_*`` helpers the REST endpoints use, so a form that
passes is guaranteed to be a legal context submission.

States in the form link evidence by *form-local* refs (``evidence_refs``
→ entries in the form's ``evidence`` list); the server resolves them to
evidence row ids after insertion, since the model can't know DB ids.

**`_DEFAULT_MODEL`** = `'gpt-4o-mini'`

**`_MODEL_SET_ENV`** = `'CONTEXT_INFER_MODELS'`

**`_DEFAULT_MODEL_SET`** = `('gpt-4o-mini', 'gpt-4o', 'gpt-4.1', 'gpt-4.1-mini', 'gpt-4.1-nano', 'o4-mini')`

**`LAST_ENTITY`** = `'infer:last'`

**`INPUT_KEEP`** = `24000`

**`OUTPUT_KEEP`** = `12000`

**`SEEN_KEEP`** = `220000`

**`_SYSTEM_PROMPT`** = `'You are the CONTEXT ESTIMATOR of a Thoth deployment — the model that\nturns one observation window into a structured co`

**`_THINKING_TIERS`** = `('quick', 'standard', 'deep')`


## class `InferRequest(BaseModel)`

One inference request = one time window.

``calibration`` holds per-target-class stats (means/stds/counts/
thresholds — arbitrary JSON keyed by class). ``descriptors`` is the
physical description of the window being classified (sensor
features, RSSI/CSI summaries, occupancy probabilities, motion
variance — arbitrary JSON). The model must fill the form from
these alone.

- **`window`** = `Dict[str, Any]`
- **`calibration`** = `Dict[str, Any]`
- **`descriptors`** = `Dict[str, Any]`
- **`context`** = `Dict[str, Any]`
- **`history`** = `List[Dict[str, Any]]`
- **`coverage`** = `List[str]`
- **`thinking`** = `str`
- **`model`** = `Optional[str]`
- **`devices`** = `List[Dict[str, Any]]`
- **`gather_window_s`** = `float`
- **`entity_hint`** = `Optional[str]`
- **`dry_run`** = `bool`

## Functions

### `async infer_options(current_user: User = Depends(get_current_user)) -> Dict[str, Any]`

`@router.get('/infer/options')`

What the UI needs to drive /infer: the reasoning tiers, the
user-selectable model set (all large-context), and the resolved
default per tier.

### `async infer_last(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/infer/last')`

The last infer run's retained input/output — what the model saw
and what it produced — or 404 before the first run.

### `reason_locally(data, schema)`

### `async infer_context(body: InferRequest, current_user: User = Depends(get_scoped_principal('context:write')), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.post('/infer')`

One window → one complete context layer form.

The prediction is the function-call arguments themselves; when
``dry_run`` is false the form is also submitted to the context
store. Format violations per section are reported in the receipt
(valid sections still apply) — a malformed form can never corrupt
the store because every section is validated against the same
models as the REST endpoints.

``gather_window_s`` > 0 makes Brain assemble the comprehensive
sensor bundle server-side (device roster, node scenes with radar/
radio stats, evidence aggregates, context map). The response echoes
``seen`` — the exact payload the model received — plus ``analysis``
and ``model_text`` (what the model produced), and the run is
retained on the ``infer:last`` entity for the UI.

This is a hosted-inference boundary: the call is authorized and
metered through ``server.inference_auth`` before the model runs.

### `async get_inference_usage(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> Dict[str, Any]`

`@router.get('/inference/usage')`

Hosted-inference quota consumption for the current period.

## Internal functions

### `_allowed_models() -> List[str]`

### `_ctx_tool_schema() -> Dict[str, Any]`

OpenAI tool definition. Field names mirror the /v1/context
request models exactly (id/kind/name/attributes; subject/predicate/
object; key/value/timestamp; state key/value/entity_id...) so the
validated arguments can be applied verbatim.

### `_model_for_tier(tier: str, explicit: Optional[str] = None) -> str`

Resolve a thinking tier — or the user's explicit pick — to a
concrete model id.

An explicit ``model`` (the meter the user sets) wins over the tier
route but must belong to the allowed set — every entry is a
large-context (≥128k) gpt-4o-class model or better. ``standard``
keeps the historical env knobs (``CONTEXT_INFER_MODEL`` →
``MODEL_NAME`` → default); ``quick``/``deep`` have their own
overrides so operators can price the meter. Unknown tiers and
disallowed models are client errors.

### `_assemble_payload(request: InferRequest, db: Session, user_id: int) -> Dict[str, Any]`

Build the exact user-message payload the model sees.

Caller-supplied sections are always honored. When
``gather_window_s`` > 0 the comprehensive bundle (registered device
roster, latest per-node scenes with radar/CSI/radio stats, per-key
evidence aggregates, the context map) is assembled server-side from
stored evidence — the same bundle the context builder reads.

### `_bounded_seen(payload: Dict[str, Any]) -> Dict[str, Any]`

Response echo of what the model saw — the full payload unless it
exceeds the response budget, then per-section sizes so the UI can
still show what was included.

### `_openai_form(request: InferRequest, *, payload: Optional[Dict[str, Any]] = None, usage_out: Optional[Dict[str, Any]] = None) -> Dict[str, Any]`

Force the model to fill the form — returns ``{"form": args,
"model_text": <any stray assistant text>}``.

``payload`` is the assembled user message (from
``_assemble_payload``); when omitted a minimal payload is built
from the request fields. ``usage_out``, when supplied, is filled
with metering fields (``model_id``, ``tokens``, ``tier``) for the
inference ledger.

### `_merge_rooms(existing: Any, proposed: List[Any], fp_idx: Dict[str, str]) -> List[Dict[str, Any]]`

Fold proposed place.rooms[] into the stored set, keyed by room id
or name. Device refs resolve through fingerprints (a MAC/beacon ref
lands on the canonical device:<uuid>); user-set ``manual`` placement/
orientation entries are authoritative and survive any proposal.

### `_load_attrs(db: Session, user_id: int, key: str) -> Dict[str, Any]`

### `_norm_entity_id(raw_id: Any, kind: str) -> str`

Model ids must land on the canonical ``<kind>:<slug>`` convention —
an unprefixed "home"/"owner" would otherwise mint a sibling entity
next to the seeded ``place:home``/``person:owner`` anchors.

### `_apply_form(db: Session, user_id: int, form: Dict[str, Any]) -> Dict[str, Any]`

Validate + persist a predicted form via the shared apply_*
helpers. Raises HTTPException(422) on the first format violation —
the submission is all-or-nothing per section order:
entities → relationships → evidence → states.

### `_persist_last(db: Session, user_id: int, *, payload: Dict[str, Any], result: Dict[str, Any], now: float) -> None`

Retain what the model saw + produced on the ``infer:last``
system entity — the audit the UI renders (bounded, never
authoritative).
