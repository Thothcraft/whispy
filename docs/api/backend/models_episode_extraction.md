# `models.episode_extraction`

<small>`models/episode_extraction.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/episode_extraction.py)</small>

Episode-only extraction metadata, loaded after the notes flag is enabled.

## class `ExtractedNoteClaim(BaseModel)`

Generation supplies bindings; source metadata is exclusively server authored.

- **`model_config`** = `ConfigDict(populate_by_name=True)`
- **`text`** = `str`
- **`target`** = `str`
- **`evidence_ids`** = `List[str]`
- **`provenance`** = `Literal['said', 'shown', 'written', 'inferred']`

## class `EpisodeStructuredExtraction(RichStructuredExtraction)`

Additive claim metadata; only the episode flag selects this schema.

- **`note_claims`** = `List[ExtractedNoteClaim]`

### `to_structured(self) -> Structured`
