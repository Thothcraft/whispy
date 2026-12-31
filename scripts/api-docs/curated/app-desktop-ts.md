## Architecture overview

The Windows/Linux desktop client is an Electron + React + TypeScript app built
with electron-vite. One codebase ships both platforms.

Layout under `src/`:

- **`main/`** — the Electron main process: window management (including the
  top-edge companion bar), tray, auto-updater, permissions, OCR/native helper
  orchestration.
- **`renderer/`** — the React UI.
- **`preload/`** — the context-isolated bridge surface.
- **`shared/`** — types and logic common to main and renderer.

Notable design docs in the repo: `docs/bar-gotchas.md` (the companion bar's
non-obvious pathologies), `docs/conversation-sync.md` (offline-retry outbox),
`docs/multi-worktree-dev.md`.
