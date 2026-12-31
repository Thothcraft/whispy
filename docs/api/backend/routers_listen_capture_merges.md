# `routers.listen.capture_merges`

<small>`routers/listen/capture_merges.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/listen/capture_merges.py)</small>

Session-local merge proofs; separate from Firestore payloads and retry receipts.

## Functions

### `snapshot_proofs(tails: CaptureMergeTails, conversation_id: str, fresh: List[TranscriptSegment]) -> Dict[str, Dict[str, CaptureWindowProof]]`

### `acknowledge_proofs(tails: CaptureMergeTails, conversation_id: str, proofs: Dict[str, CaptureWindowProof]) -> None`
