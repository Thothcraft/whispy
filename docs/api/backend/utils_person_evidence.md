# `utils.person_evidence`

<small>`utils/person_evidence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/person_evidence.py)</small>

How one manual assignment changes people's ``label_evidence`` tallies (pure, no IO).

Used inside the manual-assignment transaction and by the receipt backfill. Counter
names, weights and the band mapping live in ``models.person_confidence``.

## Functions

### `assignment_evidence(before: Sequence[Mapping[str, Any]], *, person_id: Optional[str], source: str) -> Dict[str, str]`

person_id -> counter key that one manual assignment earns, from the segments it relabeled.

``before`` are the relabeled segments as they were before the assignment. The
target gains one event; a person whose automatic match was moved away gains a
correction. Segments already labeled by hand to the target earn nothing.

### `reconcile_evidence(evidence: Optional[Mapping[str, Any]], ledger: Optional[Mapping[str, Any]], conversation_id: str, kind: Optional[str], still_labeled: bool, generation: int, now: datetime) -> Tuple[Optional[Dict[str, Any]], Dict[str, Any]]`

Reconcile one conversation's contribution, fenced by its assignment generation.

The durable ledger lives in the encrypted manual-assignment receipt, not the
person's bounded diagnostic key cache. One positive contribution per person
per conversation uses the strongest observed source; it is retracted when
no reviewed segment remains. Automatic corrections remain negative history.

### `receipt_person_ids(receipt: Optional[Mapping[str, Any]]) -> List[str]`

People named by explicit decisions in one conversation's manual-assignment receipt.

### `person_updates_for_assignment(people: Mapping[str, Optional[Mapping[str, Any]]], previous: Iterable[str], person_id: Optional[str], before: Sequence[Mapping[str, Any]], source: str, conversation_id: str, resolved: Sequence[str], now: datetime, receipt: Dict[str, Any], after: Sequence[Mapping[str, Any]], rejected_person_id: Optional[str] = None, save_other_voice_profiles: bool = True, source_conversation_ids: Sequence[str] = ()) -> Tuple[Dict[str, Dict[str, Any]], List[str]]`

Every person-document write one manual assignment makes, and the sample paths it retires.

``people`` holds the documents read in the transaction (missing people map to None).
A person who loses the relabeled segments has a speech profile taught from them
fenced off; every person the assignment earns evidence for gets its new tally.

## Internal functions

### `_auto(segment: Mapping[str, Any]) -> bool`
