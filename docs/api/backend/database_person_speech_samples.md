# `database.person_speech_samples`

<small>`database/person_speech_samples.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/person_speech_samples.py)</small>

Atomic sample append and transcript alignment for owner-scoped People.

## Functions

### `add_sample_transaction(transaction, person_ref, sample_path, transcript, max_samples)`

`@transactional`

Transaction to atomically add sample and transcript.
