# `utils.agent_capabilities.evidence`

<small>`utils/agent_capabilities/evidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/agent_capabilities/evidence.py)</small>

Session evidence snapshots; roles never enter product fingerprints.

**`PERSON_MODEL_FIELDS`** = `('id', 'entity_id', 'type', 'name', 'aliases', 'subtitle', 'role', 'organization_id', 'is_dismissed', 'user_confirmed', `

**`VOICE_MARKERS`** = `('speaker_embedding', 'speech_samples', 'person_voice_base', 'person_voice_confirmations')`


## class `EvidenceRecords(dict)`

Roles live outside storage snapshots so Review fingerprints stay intact.

### `__init__(self, records = (), *, targets = None)`

## Functions

### `model_view(ref, row)`

What a model may see of a record; staging keeps the full row to judge protection.
