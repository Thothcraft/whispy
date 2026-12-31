# `database.jobstore.cohort`

<small>`database/jobstore/cohort.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/jobstore/cohort.py)</small>

Pure, live cohort policy for copies; this module never reads either database.

Production copying resolves one owner from the current primary document. Shared
rows are deliberately omitted rather than admitting an entire scheduler shard.
``None`` means retire any existing copy, not leave a previous copy untouched.
Staging and test document shapes retain their existing projection contract;
their namespace/target admission remains the factory's responsibility.

**`DOCUMENT_OWNER_TABLES`** = `frozenset({'jobs', 'results', 'intakes', 'artifacts'})`

**`OWNER_KEYED_TABLES`** = `frozenset({'owners', 'merge_holds', 'allowance_holds'})`

**`SHARED_TABLES`** = `frozenset({'control', 'gpus', 'pull_claims'})`

**`CLASSIFIED_TABLES`** = `DOCUMENT_OWNER_TABLES | OWNER_KEYED_TABLES | SHARED_TABLES | {'queues'}`

**`_OWNER_KEY`** = `re.compile('[0-9a-f]{64}')`

**`_QUEUE_KEY`** = `re.compile('[012]_([0-9a-f]{64})')`

**`_OFF`** = `frozenset({'0', 'false', 'off', 'no'})`


## Functions

### `production_policy_applies(namespace: str) -> bool`

Read deployment identity at the call boundary, including cached handles.

### `resolve_owner_key(table: str, key: object, doc: object) -> str | None`

Resolve a canonical owner, requiring every present ownership claim to agree.

Absence permits a table-specific key fallback; an explicitly malformed or
null field does not. No lookup of jobs, claims or other documents is allowed.

### `classify_document(namespace: str, table: str, key: str, doc: dict) -> DocumentClassification`

Classify a current primary row without caching owner or environment state.

### `project_document(namespace: str, table: str, key: str, doc: dict) -> dict | None`

Return an independent selected document, or signal copy retirement.

Field omissions shared with the staging mirror still belong to the caller.
Both a killed cohort and an owner removed by a threshold reduction retire.
