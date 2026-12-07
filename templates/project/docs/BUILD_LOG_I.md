# Build log I

The project's long-term memory: every change, in order, with why it was made and how
it was checked. `docs/ROADMAP.md` (short-term memory) links here. Not startup
reading; consult it when a task needs history.

Rules (see `.clinerules`):

- Every task adds a dated entry before it is reported complete, newest last.
- An entry records what changed and why, owner decisions, validation actually run
  (local, hosted CI, owner checks, and what was not checked), branch/commit/PR state,
  and follow-ups. Later events (merge, release) go in later entries.
- This file is capped at 1500 lines. When an entry would pass the cap, start
  `BUILD_LOG_II.md` with a line naming this file and its final length, then update
  the active-log references in `.clinerules` and `docs/ROADMAP.md`.
- Do not record secrets, credentials or private customer data.

## YYYY-MM-DD - Build log started

- Replace this example with the project's first entry.
