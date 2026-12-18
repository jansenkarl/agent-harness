# Build log I

The harness's long-term memory: every change, in order, with why it was made and how
it was checked. `docs/ROADMAP.md` links here. Not startup reading. Entries before
2026-12-06 were kept in `docs/CHANGELOG.md` (newest first); they are reproduced
below unchanged except for order and heading format.

Rules: `.clinerules`. Cap: 1500 lines, then `BUILD_LOG_II.md`.

## 2026-11-11 - Initial foundation

- Seeded public toolkit with curated global defaults, adapters, project templates,
  read-only Git helpers, synthetic tests and installation guidance.
- Created a minimal initial main commit to permit a reviewable foundation PR.
- License and follow-up skills remain owner decisions/planned work.
- Local foundation suite: 35 tests pass. Selected Vitest 4.1.12 after the initial
  dependency audit identified advisories in the earlier test-runner patch version.

## 2026-11-12 - Review skills

- Added instruction-maintenance and code-review skills, four synthetic evaluation
  cases, optional installation guidance and evaluation methodology/results.
- Eight isolated paired executions passed their output-only criteria: four with
  skills and four baselines. No measured improvement; criteria were non-discriminating.
  Timing/token metrics and execution transcripts were unavailable. Human review,
  automatic triggering and broader adoption remain unverified.
- Generated ignored local benchmark summaries and static review pages. Raw outputs
  are excluded from publication. Both skills passed static validation; the existing
  35-test local suite and whitespace checks passed.
- This slice extends foundation PR #1; merge and license selection await owner
  decisions. Skill installation remains an explicit adoption step.

## 2026-11-12 - MIT license

- Owner selected MIT. Added the standard license with copyright attribution to
  `jansenkarl`, package metadata, and updated README/current-state/roadmap references.
- Reviewed the license and metadata diff; whitespace checks passed. This
  documentation/metadata change extends PR #1; merge awaits owner instruction.

## 2026-11-20 - Remote-base freshness

- Added a rule to the shared Git lifecycle (Isolate step) and global preferences:
  fetch, branch from `origin/<baseBranch>`, and read release state from the fetched
  remote branch. Origin: in a downstream project the local `main` lagged the remote
  by a full release because PRs merged on the host and release work ran in another
  worktree. A feature branch was then cut from the stale base and the production
  version was misreported. Documentation-only; the read-only helpers still do not
  check base freshness (possible follow-up: report behind-count in `git:status`).
  Extends PR #1.

## 2026-11-21 - Harness methodology comparison

- Added `docs/Nov21_Harness_Loop_Graph_Comparison.md`, comparing Whitemon's
  practitioner article with the current policies, templates, Git helpers and tests.
- Prioritized task contracts, bounded feedback, targeted policy checks and adoption
  evidence; retained the recommendation to defer orchestration until justified.
- Recommendations only; no runtime or authorization policy changes. Local baseline:
  all 35 Git-helper tests passed. Article access and evidence limits are in the report.

## 2026-11-23 - Main branch protection

- With explicit owner approval, created active GitHub ruleset `Protect main`
  (ID `27957943`) targeting `refs/heads/main`, with no bypass actors.
- Requires PRs, resolved review conversations, and the GitHub Actions `validate`
  check with an up-to-date branch. Blocks deletion and force pushes. Required
  approving reviews remain zero so a solo maintainer can merge their own PR.
- Verified the saved ruleset and effective branch rules through the GitHub API.
  This is configuration evidence, not a destructive bypass test. PR #1 remains
  open; merge still requires separate owner authorization.

## 2026-12-01 - First fresh-project adoption

- Adopted the harness in a new iOS project (RTFM Player Remote) and applied its
  findings:
  - `git:status` now reports a brand-new repository instead of failing: with no
    Git remote it reads local state only (`repository: null`, blocker
    `no_remote`), and a branch without commits reports `head: ""` (blocker
    `no_commits`). With a remote, GitHub read failures still mean readiness is
    unknown.
  - Added `templates/project/.github/workflows/ci.yml` (starter `validate` job;
    notes on hosted versus self-hosted runners) and
    `templates/project/scripts/check_file_sizes.py` (portable, standard library).
  - The harness now enforces its own 300-line rule (`npm run check:sizes`, in CI).
  - `docs/INSTALLATION.md`: projects that don't use Node, new repositories, size
    rule, products spanning repositories, the build-log opt-in, and choosing a CI
    runner.
- Tests: 43 passed (new: local-only status for no remote, no commits and both;
  GitHub errors still fail closed; size-check pass, warn, fail and skip cases). The
  new status tests fail against the previous helpers.

## 2026-12-06 - Project memory by default: short roadmap and build-log series

- Owner decision: make the RTFM License Server's system the default for every
  project. A short roadmap is short-term memory; a numbered build-log series that
  records every change is long-term memory. Previously the build log was an
  opt-in single file with no cap, and `global/PREFERENCES.md` said not to invent a
  mandatory build log.
- Templates: `docs/BUILD_LOG_I.md` (replaces `docs/BUILD_LOG.md`; entry contents and
  the 1500-line Roman-numeral rollover), a new short `docs/ROADMAP.md`, and
  `.clinerules` and `.context.md` rules: a dated entry per task before completion;
  history stays out of `.context.md` and the roadmap.
- New `templates/project/scripts/check_docs.py` (standard library). It fails a log
  over 1500 lines, a roadmap over 200 or `.context.md` over 250 lines (warnings at
  150 and 200), rule or roadmap files that do not name the active log, and, with
  `--require-log-change BASE`, a change that adds no entry. The starter CI runs it.
- `global/PREFERENCES.md`, `adapters/AGENTS.md` and `adapters/cline.md`: the roadmap
  is startup reading and the build log is the default history. A project without
  one is told and offered adoption, not changed silently. `docs/INSTALLATION.md`:
  adopting it in existing projects (reconstructed entries from Git and PR history;
  earlier history files kept as archives).
- This repository adopts it: `docs/CHANGELOG.md` became this file (oldest first),
  `npm run check:docs` and a CI step that requires an entry in each pull request.
- First adopter: ClearBudget, whose agents had been told not to create a build log.
- Validation: see the pull request; new `test/docCheck.test.ts` covers passing,
  missing log, log over cap, roadmap and context caps, numeral ordering and stale
  pointers, and the required entry against a Git base.

## 2026-12-18 - UI/UX style guide in the project template

- Owner request: every project needs `docs/STYLE_GUIDE.md`, the owner's look-and-feel
  preferences (buttons, color palette, typography and so on), consulted before any
  UI/UX change so each request stays consistent with the last. A project adopted
  from the harness had none until the owner asked; the harness never mentioned one.
- Patterned on the owner's existing guides (a concise operator-UX guide and a
  token-table console guide), not copied: the template holds prompts only.
- New `templates/project/docs/STYLE_GUIDE.md`: source-of-truth files, principles,
  color tokens (light/dark), typography, layout and spacing, button roles, forms
  and feedback, icons and motion, accessibility and review, known deviations.
- Rule added to `templates/project/.clinerules` (read before any visible change;
  extend the guide in the same change; no deviations without approval) and a pointer
  in `templates/project/.context.md`. `global/PREFERENCES.md`, `adapters/AGENTS.md`
  and `adapters/cline.md` name it; a UI project without a guide is told and offered
  adoption. `docs/INSTALLATION.md` covers filling it in at adoption and writing one
  for an existing project. README and roadmap updated.
- Not enforced by `check_docs.py`: projects without a UI make presence a poor check.
- Follow-up for the owner: the installed `~/.claude/CLAUDE.md` (and other tools'
  global copies) mirror `global/PREFERENCES.md` and need the reviewed update.
- Validation (local): `npm test` 49 passed; `npm run check:sizes` 0 over limits;
  `npm run check:docs` passed (139/1500 lines); `git diff --check` clean. Hosted CI:
  see the pull request.
