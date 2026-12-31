# `utils.text_utils`

<small>`utils/text_utils.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/text_utils.py)</small>

## Functions

### `compute_text_similarity(text1: str, text2: str) -> float`

Compute text similarity using character trigram Jaccard.
Language-agnostic: works for all languages including CJK.

Returns:
    Similarity score 0.0 to 1.0 (1.0 = identical)

### `compute_text_containment(transcript: str, expected: str) -> float`

Compute containment of transcript trigrams within expected text.
Language-agnostic: works for all languages including CJK.

Args:
    transcript: Transcript text to check for containment
    expected: Expected text that should contain the transcript

Returns:
    Containment score 0.0 to 1.0 (1.0 = fully contained)

## Internal functions

### `_normalize_text(text: str) -> str`

Normalize text: canonical NFC composition, lowercase, and collapse whitespace.

### `_get_trigrams(text: str) -> Set[str]`

Get character trigrams from normalized text.
