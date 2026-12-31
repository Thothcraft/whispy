# `utils.llm.vertex_pt_routing`

<small>`utils/llm/vertex_pt_routing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/vertex_pt_routing.py)</small>

Vertex Provisioned Throughput routing policy for company-paid Gemini text.

Pure decision logic: managed_generation_action consumes the declarative inactive
destinations and exclusive-order evidence. UNKNOWN retains old dedicated service;
INACTIVE sends every non-Dream serving lane to the existing Luna route.
Endpoint and legacy direct-routing helpers are retained for the BYOK boundary;
the shared Gemini ladders below cannot serve company-paid generation. No I/O, no clock, no Redis —
the proxy injects observations and owns every side effect, so every rule here
is unit-testable without a network.

Prices per 1M tokens (Vertex global endpoint). The 2.5 Flash price is the
Vertex AI Gemini 2.5 Standard tier verified 2026-10-18 at
https://cloud.google.com/vertex-ai/generative-ai/pricing (the earlier figures
were the Priority tier); the 3.1 Flash-Lite price matches the gateway card
checked 2026-10-15. The 3.8 Flash entry is the scheduled standard rate
effective 2027-01-01; its introductory rate through 2026-12-31 is half that
amount. 2.5 Flash-Lite and 2.5 Pro keep the existing routing reference
prices because the gateway table has no cards for those models.

    gemini-2.5-flash-lite   $0.10 in / $0.40 out
    gemini-3.1-flash-lite   $0.25 in / $1.50 out
    gemini-2.5-flash        $0.30 in / $2.50 out
    gemini-2.5-pro          $1.25 in / $10.00 out
    gemini-3.8-flash        $1.50 in / $7.50 out (standard, from 2027-01-01)

`gemini-3.1-flash-lite` is NOT the same price class as `gemini-2.5-flash-lite`
(2.5x in / 3.75x out). It is cheaper than `gemini-2.5-flash` and far cheaper
than `gemini-2.5-pro`. These prices explain the legacy shared ladder; they do
not authorize company-paid generation on shared capacity.

**`PT_MODEL_CURRENT`** = `'gemini-2.5-flash'`

**`PT_MODEL_TARGET`** = `'gemini-3.8-flash'`

**`OVERFLOW_PREFERENCE`** = `('gemini-3.1-flash-lite', 'gemini-2.5-flash-lite')`

**`OVERFLOW_ORIGIN_OPTION`** = `'pt_overflow_origin'`

**`MULTI_REGION_ENDPOINT_FAMILIES`** = `('gemini-3',)`

**`MULTI_REGION_HOST`** = `'aiplatform.googleapis.com'`

**`MULTI_REGION_LOCATION`** = `'us'`

**`REQUEST_TYPE_HEADER`** = `'X-Vertex-AI-LLM-Request-Type'`

**`REQUEST_TYPE_DEDICATED`** = `'dedicated'`

**`REQUEST_TYPE_SHARED`** = `'shared'`

**`PT_MODEL_OVERRIDE_ENV`** = `'OMI_VERTEX_PT_MODEL'`

**`OVERFLOW_MODEL_OVERRIDE_ENV`** = `'OMI_GEMINI_OVERFLOW_MODEL'`

**`OVERFLOW_ENABLED_ENV`** = `'OMI_GEMINI_OVERFLOW_ENABLED'`

**`MULTI_REGION_LOCATION_ENV`** = `'OMI_VERTEX_GLOBAL_LOCATION'`

**`REGIONAL_LOCATION_ENV`** = `'GCP_LOCATION'`

**`COMPANY_PAID_VERTEX_TEXT_MODELS`** = `frozenset({PT_MODEL_CURRENT, PT_MODEL_TARGET, 'gemini-3.1-flash-lite', 'gemini-2.5-flash-lite'})`

**`_PROHIBITED_COMPANY_PAID_SHAPES`** = `('-pro', '-image', 'imagen')`

**`DESKTOP_EMBEDDING_MODEL`** = `'gemini-embedding-001'`

**`PT_TARGET_LOCATION_ENV`** = `'OMI_VERTEX_PT_TARGET_LOCATION'`

**`RESERVED_CAPACITY_OPTION`** = `'reserved_capacity_only'`

**`LUNA_FALLBACK`** = `{'provider': 'openai', 'model': LUNA.model}`

**`DESKTOP_LUNA_LANE_ID`** = `'omi:auto:desktop-luna'`


## Functions

### `uses_multi_region_endpoint(model: str) -> bool`

Whether a model is served only on the multi-region Vertex endpoint.

Decided by model FAMILY, never by what happens to answer. `gemini-2.5-flash`
also returns 200 on `locations/us` and `locations/global`, but sending it
there would bypass the regional Provisioned Throughput order and bill
on-demand while the reservation kept charging — the 2026-08-04 double-pay
incident. "Route whatever works multi-region to multi-region" is the
simplification that reintroduces it.

### `vertex_endpoint(*, model: str, regional_location: str, multi_region_location: str = MULTI_REGION_LOCATION) -> tuple[str, str]`

Return the (host, location) pair a model must be addressed with.

Location is resolved PER MODEL, never once per process: a fallback chain
routinely crosses families, so the reservation model and the model that
absorbs its overflow can legitimately live on different endpoints. Building
one regional URL for everything is what made every Gemini 3.x request 404.

### `thinking_config_for(*, budget: int) -> dict[str, object]`

Legacy 2.5/3.1 budget helper; 3.8 attempts use model_payload's low level.

3.1 Flash-Lite accepted budgets in the 2026-08-18 probe, while 2.5
rejects thinkingLevel. Adapt the body for each actual serving model.

### `is_prohibited_company_paid_model(model: str) -> bool`

Whether a model is a Pro-text / image-output shape the company must not pay for.

Scoped to the Gemini/Imagen family so non-Google model ids that merely
contain the substrings (Perplexity `sonar-pro`) stay routable.

### `company_paid_vertex_text_model(model: str, *, knob: str = '') -> str`

Validate a company-paid Vertex text serving pin; ValueError otherwise.

Overrides exist to move traffic between declared anchors (pin the
reservation back during a bad auto-promotion), never to introduce a new
model — least of all a Pro/image-output PayGo SKU — without a code change.

### `resolve_pt_models(states: Mapping[str, State], *, override: str = '') -> frozenset[str]`

All protected capacity, after per-model override resolution at the boundary.

### `lane_overflow_origin(lane_key: str) -> str`

Declared origin for a feature or desktop anchor, or '' when unset.

### `overflow_origin_from_request(request: Mapping[str, object]) -> str`

Origin stamped on a gateway provider request, or '' when absent.

### `model_within_origin_price(candidate: str, origin: str) -> bool`

Whether `candidate` costs no more than `origin` on input and on output.

An unknown price fails closed: a ceiling that cannot be checked must not
admit the candidate.

### `resolve_overflow_model(*, pt_model: str, override: str = '', origin_model: str = '') -> str`

Which model absorbs work that prepaid capacity cannot serve.

Never returns `pt_model`: overflow exists to spare the reservation, so
routing it back onto the reservation would defeat the quota entirely
(FC-degraded-fallback-consumes-protected-budget). When `origin_model` is
set, the choice must also cost no more than that origin on input and output.

### `resolve_overflow_ladder(*, pt_model: str, override: str = '', origin_model: str = '', protected_models: Iterable[str] = ()) -> tuple[str, ...]`

Every on-demand model that may absorb work, best first.

A ladder rather than a single model so a rung that cannot be called at all
falls through to one that can, instead of failing the request. Never
includes `pt_model` (FC-degraded-fallback-consumes-protected-budget).

`origin_model` is the lane's price ceiling. Candidates above that model's
input or output list price are dropped. Unset, the declared ladder is
returned unchanged (FC-degraded-fallback-exceeds-origin-price).

### `resolve_fallback_chain(*, model: str, pt_model: str, unreachable: Iterable[str] = (), override: str = '', origin_model: str = '', protected_models: Iterable[str] = ()) -> tuple[str, ...]`

Models that may serve `model`'s traffic when `model` itself cannot, best first.

Generalizes the overflow ladder to every routable model. Two filters apply
to the declared chain:

  * `pt_model` is removed — a degraded request must never be answered out
    of the prepaid reservation
    (FC-degraded-fallback-consumes-protected-budget).
  * `unreachable` is removed — models a real `generateContent` attempt has
    already proved uncallable. Keeping such a rung would spend a round trip
    to fail on every request.

`override` is the operator pin and replaces the whole chain, which is what
makes a bad table correctable without a deploy. It is still refused when it
aliases the reservation, and it can never point a model at itself.

`origin_model` applies the same price ceiling as the overflow ladder.
Unset, the filtered declared chain is returned unchanged.

### `request_type_for(*, model: str, pt_model: str) -> str`

Header value for a model: prepaid capacity only exists for the PT model.

Requesting `dedicated` for the PT model converts silent spillover into a
429 the caller can act on. Everything else is explicitly `shared` so it can
never draw down the reservation.

### `is_provisioned_capacity_exhausted(status: int, message: str) -> bool`

Whether a response matches the ambiguous absent-or-full capacity signature.

Vertex returns the same capacity signature for absent and saturated orders.
Neither establishes reservation state. Ordinary per-project rate limiting
must not fall back to on-demand; treating a
generic 429 as overflow would convert real backpressure into extra spend.

### `is_model_unavailable(status: int, message: str) -> bool`

Whether a model is not reachable at the endpoint the request used.

Distinct from both exhaustion and absent capacity: those mean "the model
works but prepaid throughput did not serve this request". This means the
publisher model does not exist at the host/location that was addressed, so
every identically-routed request to it fails.

The 2026-08-18 production case was exactly this: `gemini-3.1-flash-lite` is
served only on the global endpoint, so every regional URL returned 404
while the model itself was callable. `vertex_endpoint` is the fix; this
predicate is the safety net for the next model whose serving surface does
not match the URL the proxy builds.

### `is_provisioned_capacity_absent(status: int, message: str) -> bool`

Whether `dedicated` failed because no PT order exists for the model.

Distinct from exhaustion: absence is the steady state for a migration
target that has not provisioned yet, and must not be read as 'live'.

### `desktop_text_lane_id(model: str) -> str | None`

Gateway lane id for a desktop-requested company-paid text model.

### `desktop_serving_model(model: str, *, override: str = '') -> str`

The model that actually serves a company-paid desktop request for `model`.

Static compatibility anchor only; live managed routing must additionally
consume reservation evidence through managed_generation_action. The retiring
2.5 model is never eligible for shared capacity.

### `target_capacity_endpoint(*, location: str) -> tuple[str, str]`

Accept a declared regional/us/global order location without guessing its shape.

### `model_payload(payload: Mapping[str, object], model: str) -> dict[str, object]`

Adapt thinking and legacy tool history for the model actually serving.

### `reservation_capacity(model: str, states: Mapping[str, State], *, override: str = '', lane: str = '') -> str`

### `protected_reservations(states: Mapping[str, State]) -> frozenset[str]`

### `reservation_endpoint(model: str, env: Mapping[str, str]) -> tuple[str, str]`

### `recovery_action(model: str, capacity: str, status: int, message: str, *, overflow_enabled: bool) -> str`

One transport-independent policy; generic backpressure never buys a retry.

### `cutover_states(observed: Mapping[str, State], effective: Mapping[str, State], *, env: Mapping[str, str] | None = None) -> dict[str, State]`

An old-model operator pin cannot reverse positive order-move evidence.

### `request_policy_lane(request: Mapping[str, Any], *, platform: str | None, tag: str | None, feature: str | None = None) -> str`

### `managed_generation_action(anchor: str, states: Mapping[str, State], *, override: str = '', lane: str = 'desktop_other') -> Action`

Resolve paid aliases without shared Gemini. INACTIVE choices are table owned.

UNKNOWN old-order evidence keeps 2.5 dedicated until positive move evidence;
Dream has a separate, stricter admission and never calls this policy.

### `reserved_generation_model(anchor: str, states: Mapping[str, State], *, override: str = '', lane: str = 'desktop_other') -> str | None`

## Internal functions

### `_normalize(model: str) -> str`

### `_list_price(model: str) -> tuple[float, float] | None`

### `_under_origin_ceiling(chain: tuple[str, ...], origin_model: str) -> tuple[str, ...]`

Drop rungs above `origin_model`'s list price. No origin leaves `chain`.

### `_legacy_tool_signature(content: object) -> object`
