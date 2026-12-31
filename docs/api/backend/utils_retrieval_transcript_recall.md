# `utils.retrieval.transcript_recall`

<small>`utils/retrieval/transcript_recall.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/retrieval/transcript_recall.py)</small>

Turn-local evidence gate for explicit transcript recall; contains no speech.

**`UNVERIFIED_TRANSCRIPT_ANSWER`** = `"I couldn't verify that from the saved transcripts searched so far. I won't guess; a narrower date or another phrase can`

**`_STATE_KEY`** = `'_transcript_recall_evidence'`

**`TRANSCRIPT_RECALL_INSTRUCTIONS`** = `'\n<transcript_recall>\nWhen the user asks to search transcripts or verify a spoken detail, call search_conversations_to`


## class `TranscriptRecallEvidence`

Decorators: `dataclass`

- **`found`** = `bool`

## Functions

### `begin_transcript_recall(configurable: dict[str, Any]) -> TranscriptRecallEvidence`

### `transcript_recall_unverified(configurable: dict[str, Any]) -> bool`
