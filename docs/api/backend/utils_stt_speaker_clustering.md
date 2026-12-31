# `utils.stt.speaker_clustering`

<small>`utils/stt/speaker_clustering.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/speaker_clustering.py)</small>

Policy shared by backend-side speaker-embedding clustering paths.

**`SPEAKER_CLUSTERING_THRESHOLD`** = `ONLINE_CLUSTER.distance`

**`SPEAKER_CLUSTERING_MAX_SPEAKERS`** = `max(1, int(os.getenv('SPEAKER_CLUSTERING_MAX_SPEAKERS', '8')))`


## Functions

### `select_speaker_cluster(embedding: Any, centroids: Sequence[Any], distance: Callable[[Any, Any], float], *, threshold: float = SPEAKER_CLUSTERING_THRESHOLD, max_speakers: int = SPEAKER_CLUSTERING_MAX_SPEAKERS) -> tuple[int, bool, float, bool]`

Return ``(index, create_new, distance, capped)`` for bounded greedy clustering.

A miss creates a centroid only while capacity remains. At capacity, the
nearest existing centroid wins regardless of the threshold — ``capped`` is
then True so callers can report the forced merge (it is a degraded,
misattribution-prone outcome, not a match) and keep the miss out of the
centroid's running mean. Audio/text is never dropped and no overflow ID is
invented.
