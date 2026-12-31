# `utils.backlog_metrics`

<small>`utils/backlog_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/backlog_metrics.py)</small>

Backlog state-machine transitions, one static-label counter.

Each switch in config/backlog_state_machine.py has a rate the agent-tier alerts
in charts/monitoring/alerts/backlog-state-machine.json can read. Labels are a
closed set; no uid, segment or conversation identity.

**`TRANSITIONS`** = `('held_redrive_budget_spent',)`

**`TERMINAL_TRANSITIONS`** = `Counter('omi_backlog_state_transitions_total', 'Backlog state-machine transitions; content always retained', ['transitio`


## Functions

### `record_transition(transition: str, count: int = 1) -> None`
