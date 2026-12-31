# `utils.task_intelligence.workstream_index`

<small>`utils/task_intelligence/workstream_index.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/task_intelligence/workstream_index.py)</small>

Derived, rebuildable workstream retrieval index maintenance.

## Functions

### `refresh_workstream_association_index(uid: str, workstream_id: str, *, firestore_client = None, hydrate: Callable[..., Optional[Workstream]] = workstreams_db.get_workstream, upsert_index: Callable[..., bool] = upsert_workstream_association_vector, delete_index: Callable[..., bool] = delete_workstream_association_vector) -> bool`

### `rebuild_workstream_association_index(uid: str, *, firestore_client = None, list_source: Callable[..., list[Workstream]] = workstreams_db.list_open_workstreams, reset_index: Callable[..., bool] = reset_workstream_association_vectors, upsert_index: Callable[..., bool] = upsert_workstream_association_vector) -> WorkstreamIndexRebuildReport`
