# `utils.observability.billing_ledger`

<small>`utils/observability/billing_ledger.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/observability/billing_ledger.py)</small>

Closed, zero-initialized billing delivery counters. No account/event labels.

**`OUTCOMES`** = `('claimed', 'duplicate', 'busy', 'acknowledged', 'retryable_skip', 'out_of_order', 'claim_error', 'finish_error', 'handl`

**`LEDGER`** = `Counter('omi_billing_webhook_ledger_total', 'Durable billing delivery ledger outcomes.', ['outcome'])`


## Functions

### `record_outcome(outcome: str) -> None`
