# `utils.llm.trends`

<small>`utils/llm/trends.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/llm/trends.py)</small>

## class `Item(BaseModel)`

- **`category`** = `TrendEnum`
- **`type`** = `TrendType`
- **`topic`** = `str`

## class `ExpectedOutput(BaseModel)`

- **`items`** = `List[Item]`

## Functions

### `trends_extractor(uid: str, transcript_segments: List[TranscriptSegment], person_ids: List[str]) -> List[Item]`
