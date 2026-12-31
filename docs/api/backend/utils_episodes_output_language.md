# `utils.episodes.output_language`

<small>`utils/episodes/output_language.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/episodes/output_language.py)</small>

L3 output-language authority at the episode prompt boundary.

The moment prompt is pinned to one resolved language on every path (kill switch
``EPISODE_OUTPUT_LANGUAGE_PIN``): the user's explicit preference first, then the
conversation's dominant language tag — never the newest moment's speech or the
episode's previous output deciding on its own. Blank and sentinel tags
(``multi``, ``auto``, …) count as unset, so they never reach a prompt.

A state written in a different language (the wrong-language incident) is not fed
back verbatim: ``repair_instruction`` tells the model to rewrite it in the
resolved language as part of the next update, and the episode only stamps
``output_language`` once the state matches it.

**`_MIN_STATE_DETECT_CHARS`** = `20`


## Functions

### `conversation_language(uid: str, conversation_id: str, firestore_client: Any) -> Optional[str]`

The conversation's dominant language tag, for moments the stream did not carry one.

### `resolved_invoke(uid, conversation_language, invoke, *, output_language = None)`

### `stored_language(episode: Optional[Mapping[str, Any]]) -> str`

The language the episode document says its state is written in ('' when unstamped).

### `detected_state_language(episode: Optional[Mapping[str, Any]], *, hint_language: Optional[str] = None) -> str`

Detect the language in current state text, ignoring any previous stamp.

### `state_language(episode: Optional[Mapping[str, Any]], *, hint_language: Optional[str] = None) -> str`

The language the prior state is written in, checking text even when stamped.

### `resolve_episode_language(uid: str, conversation_language: Optional[str], *, preference: Optional[str] = None, segments = None) -> str`

Preference, then a capture tag supported by the dominant transcript language.

The stored episode language describes the prior state for comparison; it is
never an authority over the current resolved output language.

### `language_preference(uid: str) -> str`

Read the user's safe, normalized output-language preference once at the boundary.

### `repair_instruction(prior_language: str, output_language: str) -> str`

The directive that rewrites a wrong-language state instead of feeding it back.
