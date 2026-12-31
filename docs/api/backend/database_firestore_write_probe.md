# `database.firestore_write_probe`

<small>`database/firestore_write_probe.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/firestore_write_probe.py)</small>

Collection- and caller-level accounting for every committed Firestore write.

Cloud Monitoring's ``firestore.googleapis.com/document/write_count`` has an
``op`` label and nothing else, and Firestore data-access audit logs are off, so
a write-volume step in the bill cannot be traced to code. This probe is the
write-side twin of ``database.firestore_document_probe``.

It wraps the GAPIC transport methods ``FirestoreClient.commit`` and
``batch_write`` (and the async twins). Every SDK write reaches one of them:
``WriteBatch.commit`` (which ``DocumentReference`` ``create`` / ``set`` /
``update`` use), ``Transaction._commit``, ``DocumentReference.delete`` and
``BulkWriter``. Counting at the transport means the probe sees the request as
sent, including writes that commit-boundary patches append to it
(such as the ``database.memory_change_head`` writes). ``database._client`` installs this probe before those patches, so the
change-head wrapper calls through it with its heads already appended.

Billing assumptions (Cloud Firestore Standard pricing, encoded, not measured):

* One billed write per ``Write`` in a successful Commit, whatever it carries.
  Field transforms such as ``SERVER_TIMESTAMP`` ride inside that write. A write
  that changes nothing is still billed; Cloud Monitoring calls it UPDATE_NOOP.
* A Commit that raises is not counted: Firestore applies none of its writes,
  and an aborted transaction attempt applies none. A transaction retried three
  times and then committed counts once. DeadlineExceeded / Unavailable may
  arrive after the server applied the writes; those go to
  ``omi_firestore_ambiguous_commit_writes_total`` instead, so the main counters
  stay exact for known outcomes and the ambiguity is still visible.
* BatchWrite is not atomic. Only writes whose status code is OK are counted.
* Deletes are counted with ``op="delete"``; billing prices them under their own
  SKU. Index-entry maintenance is not billed separately and is not counted.
* Writes to a named database are labelled ``database="named"``; billing prices
  them under their own "(named databases)" SKU.

``op`` is ``create`` (precondition exists=false), ``update`` (precondition
exists=true or a last-update-time precondition: ``update()``), ``merge`` (an update mask and no precondition, an
upsert: ``set(merge=True)``), ``set`` (whole-document replace), ``delete``, or
``transform`` (a transform-only write). ``update`` and ``merge`` are split
because commit-boundary fences treat an upsert as able to create a document.

Cardinality: collection patterns reuse the read probe's allowlist. The caller
label is ``module:function`` from the first product frame, with the read
probe's plumbing rules plus the commit-boundary patches, and a separate cap
(``MAX_WRITE_CALLERS``) so write call sites never push read callers into
``other``. ``BulkWriter`` commits run on its own worker threads, so they carry
no product frame and are labelled ``other``. ``origin`` is the bounded
route/job origin the read probe uses. No uid, document id or field value is
ever a label. Recording never raises.

**`FIRESTORE_BILLED_WRITES`** = `Counter('omi_firestore_billed_writes_total', 'Billed-equivalent Firestore writes in successful commits by collection pat`

**`FIRESTORE_BILLED_WRITES_BY_CALLER`** = `Counter('omi_firestore_billed_writes_by_caller_total', 'Billed-equivalent Firestore writes by collection, op, and bounde`

**`FIRESTORE_BILLED_WRITES_BY_ORIGIN`** = `Counter('omi_firestore_billed_writes_by_origin_total', 'Billed-equivalent Firestore writes by bounded route template or `

**`FIRESTORE_AMBIGUOUS_COMMIT_WRITES`** = `Counter('omi_firestore_ambiguous_commit_writes_total', 'Writes in Firestore Commit/BatchWrite calls that failed with Dea`

**`FIRESTORE_NOOP_WRITES_BY_CALLER`** = `Counter('omi_firestore_noop_writes_by_caller_total', 'Committed Firestore writes that left the document unchanged (bille`

**`FIRESTORE_WRITE_CALLER_LABEL_OVERFLOW`** = `Counter('omi_firestore_write_caller_label_overflow_total', 'Firestore write caller labels dropped because the bounded wr`

**`MAX_WRITE_CALLERS`** = `2048`

**`_WRITE_PLUMBING_MODULES`** = `frozenset({__name__, 'database.memory_change_head', 'database.action_item_write_fence', 'database.batch_privacy_write_fe`

**`_WRITE_PLUMBING_FUNCTIONS`** = `frozenset({('utils.enrichment.outbox', '_cas'), ('utils.enrichment.outbox', '_mutate'), ('utils.enrichment.outbox', 'mut`

**`_CALLER_RE`** = `re.compile('^[a-z_][a-z0-9_]*(\\.[a-z_][a-z0-9_]*){0,6}:[A-Za-z_][A-Za-z0-9_]{0,60}$')`

**`_OTHER`** = `'other'`

**`_UNKNOWN`** = `'unknown'`

**`_PROBE_MARK`** = `'_omi_write_probe'`


## Functions

### `write_op(write: Any) -> tuple[str, str, tuple[str, ...]]`

(op, database, path parts) for one ``Write`` (proto-plus, raw pb or dict). Never raises.

### `probe_enabled() -> bool`

Kill switch, on unless the literal ``false``.

Off means the transport is never wrapped, so the labelled write series are
never created in that process. Set per service: a Cloud Run service close
to its GMP sidecar ``samples`` limit (backend/deploy/cloud_run_gmp_sidecar.yaml)
would otherwise lose its whole scrape, not just these series.

### `install_document_write_probe() -> None`

Wrap the transport's Commit and BatchWrite. Idempotent. ImportError or the kill switch skips the install.

## Internal functions

### `_bound_caller(label: str) -> str`

### `_call_site() -> str`

First product frame above the transport, as ``module:function``.

### `_split_name(name: str) -> tuple[str, tuple[str, ...]]`

``projects/p/databases/d/documents/a/b`` -> (``default``|``named``, (``a``, ``b``)).

### `_record(writes: Iterable[Any], caller: str) -> None`

Count one successful commit's writes on every counter. Never raises.

### `_request_writes(request: Any, kwargs: dict[str, Any]) -> list`

### `_applied(writes: list, response: Any) -> list`

BatchWrite: keep only writes whose per-write status is OK.

### `_timestamp(value: Any) -> tuple[int, int]`

### `_record_noops(writes: list, response: Any, caller: str) -> None`

Count Commit writes whose result update_time predates commit_time. Never raises.

### `_after(writes: list, response: Any, caller: str, partial: bool) -> None`

### `_record_ambiguous(writes: list, error: BaseException) -> None`

A Commit whose outcome is unknown may still have applied. Count it apart. Never raises.

### `_wrap(original: Any, *, partial: bool) -> Any`

### `_patch(cls: Any, name: str, factory: Callable[[Any], Any]) -> None`
