# `utils.overage`

<small>`utils/overage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/overage.py)</small>

Usage-based overage billing for plans whose catalog policy enables it.

  - Question- and cost-based allowances, along with exhaustion policy, come from
    the catalog's typed chat allocation.
  - Free, Plus, and Unlimited-v2 are hard-capped; overage is only calculated for
    plans whose catalog policy is ``overage``.
  - BYOK users bypass everything (handled in ``utils.subscription.enforce_chat_quota``).

True costs are tracked on every chat call via
``database.llm_usage.record_llm_usage_bucket`` → ``desktop_chat.cost_usd``.
This module reads those numbers rather than maintaining a parallel counter.

**Billing attribution**
  - Question-based plans (Operator, Neo): cost is attributed proportionally —
    ``overage = (excess_q / total_q) × total_real_cost × markup``. Approximate
    (a user who does cheap Qs then expensive Qs underbills), but fair enough.
  - Cost-based plans (Architect): exact. ``overage = (real_cost - cap) × markup``.

**`OVERAGE_MARKUP_MULTIPLIER`** = `float(os.getenv('OVERAGE_MARKUP_MULTIPLIER', '1.15'))`

**`PROVIDER_REFERENCE_RATES`** = `{'claude_sonnet_input_per_mtok': 3.0, 'claude_sonnet_output_per_mtok': 15.0, 'gemini_flash_input_per_mtok': 0.3, 'gemini`

**`OVERAGE_EXPLAINER_TITLE`** = `'What happens past your monthly limit?'`

**`OVERAGE_EXPLAINER_BODY`** = `"Your paid plan includes a monthly AI-usage allowance. If you go over, Omi doesn't cut you off — you stay fully function`


## Functions

### `build_explainer_text() -> str`

### `get_user_overage(uid: str, plan: PlanType) -> Dict[str, Any]`

Current-month overage snapshot for *uid* on *plan*.

Returns a dict with:
  - included_questions: plan's question allowance (or None)
  - included_cost_usd:  plan's compute-dollar allowance (or None)
  - used_questions:     questions used this month
  - excess_questions:   max(0, used_q - included_q) for question plans
  - real_cost_usd:      provider cost for entire month (from tracked data)
  - overage_usd:        accrued overage charge with markup (0 if under cap)
  - markup_multiplier:  the multiplier applied
  - reset_at:           unix ts when the monthly bucket rolls over

## Internal functions

### `_included_chat_allowance(plan: PlanType) -> tuple[Optional[int], Optional[float]]`

Return the catalog chat allowance projected to the reporting units.

The catalog stores money as integer ``usd_cent``. Conversion to dollars is
performed only at this existing API/reporting boundary. ``None`` means the
catalog explicitly declared the allowance unlimited.
