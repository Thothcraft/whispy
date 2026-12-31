# `utils.conversations.summary_selection`

<small>`utils/conversations/summary_selection.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/summary_selection.py)</small>

Canonical summary projection and primary-content selection.

The stored conversation shape has two representations of the first-party note:
``structured.overview`` is the released compatibility field and
``structured.sections`` is the structured source used by newer clients.  This
module keeps consumers from composing both representations into one view.

## class `SummarySelection`

The one body a client should render or export.

Decorators: `dataclass(frozen=True)`

- **`kind`** = `SummaryKind`
- **`content`** = `str`
- **`app_id`** = `Optional[str]`
- **`result_index`** = `Optional[int]`

## Functions

### `render_sections_markdown(sections: Any) -> str`

Render structured sections as deterministic compatibility Markdown.

Empty headings do not produce heading-only output.  Empty sections are
omitted, while body-only sections remain readable and preserve their text.

### `select_primary_summary(conversation: Any) -> SummarySelection`

Select the single primary summary body for display, copy, and sharing.

App results have explicit precedence when their content is usable, even
when the result has no app ID.  The structured section projection wins
over an identical overview so all clients agree on its provenance; a
divergent overview remains authoritative because it may be a user edit.

## Internal functions

### `_value(source: Any, key: str, default: Any = None) -> Any`

### `_text(value: Any) -> str`
