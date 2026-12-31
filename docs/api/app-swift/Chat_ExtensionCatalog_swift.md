# `ExtensionCatalog.swift`

<small>`Chat/ExtensionCatalog.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ExtensionCatalog.swift)</small>

## enum `ExtensionCatalog`

Browsable catalogs of MCP servers and skills the user has not installed yet.

Both feeds are read-only and fail-open: a catalog that is unreachable, slow, or malformed
yields no entries and leaves the installed lists — which are pure local disk reads — untouched.
Nothing here can break chat; the worst case is a missing Marketplace section.

Sources live in `~/.omi/catalogs.json` so an org can point at an internal index, and are
hand-editable like the rest of `~/.omi`. Absent or unparseable file means the defaults below.

## enum `Kind : String`

## enum `Install : Equatable`

What installing an entry writes. Resolved at browse time so the install itself is a local
file write with no second network round trip that could fail half-way.

## struct `SkillSource : Equatable`

Where a catalog skill's files live. A skill is a folder, not a file: its `SKILL.md` routinely
tells the model to run `scripts/x.py` or read `references/y.md`, and installing the Markdown
alone yields a skill whose every instruction points at something absent.

### `rawURL(for path: String)`

## struct `Entry : Identifiable, Equatable`

## struct `Source : Equatable`

## enum `Feed : Equatable`
