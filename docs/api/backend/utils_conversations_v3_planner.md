# `utils.conversations.v3.planner`

<small>`utils/conversations/v3/planner.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/v3/planner.py)</small>

Pure boundary and late-speech policy. No switch reads and no IO.

**`CAP`** = `timedelta(hours=2)`


## class `Ownership`

Who owns each planned line: one rule for the two-hour cap and ``preserve_finished_windows``.

1. Exact hold first, across every loaded row (locked, then open): the row published this segment
   (id and timing, or text without an id). A row that names the line's recording in
   ``v3_recording_ids`` wins over a legacy row that names none.
2. Only when no row holds it exactly: containment on the line's own recording, locked rows first
   (``_contains_line``: inside the row's window and its audio claim, or its window alone when the
   recording keeps no claims). A revised turn (new id, same audio) stays with its row.

A deleted locked row (a tombstone) still owns its lines, so routing keeps the deleted speech in its
own window (the builder skips it) and it never joins the valid speech either side. The cap never
reuses a tombstone's cut (``locked_run_end``).

### `__init__(self, existing, recordings = None)`

### `owner_of(self, line)`

### `locked_run_end(self, lines, offset)`

The index after the run of lines one locked row owns from ``offset``; None when it is unowned.

**Internal methods**

### `_owner(self, line)`

## Functions

### `word_count(lines)`

### `late_rewrite(*, previous_words, new_words, ended_at, now, rewrites)`

### `windows(groups, outlines, *, cohesion = False, silence_gap = SILENCE, defer_topic_lock = False, ownership = None)`

``ownership``: an ``Ownership`` over the loaded rows; the two-hour cap reuses locked rows' cuts.

### `nonoverlapping_pieces(pieces)`

### `is_unlocked(row)`

### `build(uid, window, recordings, existing = None, *, allocated = None)`

### `unavailable_preview(row, recordings)`

Settle an unprojectable preview without releasing any of its old audio claims.

### `preserve_finished_windows(planned, existing, recordings = None, *, protect_provisional = False, ownership = None)`

Late speech cannot move a published finished conversation's boundaries.

``ownership``: the plan's ``Ownership`` (the one the two-hour cap used); built here when omitted.

## Internal functions

### `_capped(lines, sections = (), ownership = None)`

Cut a stretch over two hours after the longest prefix that ends within two hours of its start; repeat.

Every part but the last locks. A cut that moved with later speech (the old middle cut) or with the
outline (a topic boundary the first paid outline adds) froze a different prefix on each pass and
stranded the lines between cuts as one-line cards. Line starts are append-only for live speech, so
this cut stays put. ``sections`` is accepted for callers and ignored on purpose.

``ownership`` (an ``Ownership``) decides who owns each line, the same way
``preserve_finished_windows`` does. A part whose first line a locked row owns keeps that row's
cut: it ends at the first line another row (open or locked) or no row owns, so rows locked by
earlier code (main cut at the middle) or an earlier pass keep their cut when a turn straddles it
or a held turn is revised, and the cap counts from there. A locked row that owns none of the
stretch's lines never cuts it.

### `_as_sections(entries: list[dict[str, Any]], *, primary: dict[str, Any] | None = None) -> list[dict[str, Any]]`

### `_fold_participating_topics(entries, counts)`

### `_fold_short_topics(lines: list, entries: list[dict[str, Any]]) -> list[dict[str, Any]]`

### `_different_people(left: dict[str, Any], right: dict[str, Any]) -> bool`

Both entries name people and share none: a change of company ends a sit-down.

### `_join_sitdown(lines: list, entries: list[dict[str, Any]]) -> list[dict[str, Any]]`

One sit-down is one conversation: neighbouring conversation entries of a stretch join.

Under a long silence gap a stretch already ends where the sit-down does, so talk inside it with the
same kind is one card; topics become sections. Entries that both name people and share none stay
apart. Short dictation between two conversation entries (under the Home word minimum) joins as a
section too; media, background and longer dictation stay their own cards.

### `_cohesive_groups(groups, outlines, sitdown = False, ownership = None) -> Iterator[tuple[dict[str, Any], list[dict[str, Any]]]]`

### `_unowned_spans(start, end, occupied)`

### `_segment_keys(row)`

### `_holds_line(row, line, keys = None)`

The row published this exact segment (id and timing, or text when it has no id).

### `_contains_line(row, line, spans)`
