# Agent harness — contributor entry point

Read `.clinerules`, `.context.md`, `docs/ROADMAP.md` and `docs/GIT_WORKFLOW.md` at task
startup.
Keep universal defaults in `global/`, tool-specific discovery in `adapters/`, and
project-specific examples in `templates/`. Do not import private project history.
Run `npm test`, `npm run check:docs` and `git diff --check` for implementation changes,
and add the task's entry to the active build log. Report branch,
commit, PR, local/hosted checks and next action. Merge only on owner instruction.
