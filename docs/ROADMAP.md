# Roadmap

Short-term memory; history is in the active build log, [`BUILD_LOG_I.md`](BUILD_LOG_I.md).

- [x] Curated global preferences and thin CLI adapters.
- [x] Project-rule/current-state/Git-policy templates.
- [x] Read-only Git status/readiness helpers and synthetic regression tests.
- [x] Explicit installation, upgrade and rollback guidance.
- [x] Owner-selected MIT license for public reuse.
- [x] Instruction-maintenance skill with preservation/scope/conflict checks.
- [x] Code-review skill focused on correctness, economy and meaningful tests.
- [ ] Broader skill adoption/trigger validation and owner feedback.
- [x] Reconcile advisory size rules with executable coverage; add portable checks
      (`templates/project/scripts/check_file_sizes.py`, also run on the harness).
- [x] Exercise adoption in a fresh project and record improvements (RTFM Player
      Remote, 2026-12-01): local-only Git status, CI template, installation notes.
- [x] Make project memory the default (2026-12-06): short roadmap, build-log series
      capped at 1500 lines, `check_docs.py` in the starter CI.
- [x] Make a UI/UX style guide part of the project template (2026-12-18):
      `templates/project/docs/STYLE_GUIDE.md`, read before any visible change.
- [ ] Report how far a branch is behind `origin/<baseBranch>` in `git:status`.
- [ ] Consider an installer or hooks only after observing repeated manual friction.

Do not add an orchestration framework merely to make the directory look complete.
