# CLAUDE.md

This repo holds Claude Code skills, not application code. There is nothing to build, install or test.

- Skills live in `.claude/skills/<name>/SKILL.md`. The ponytail skills are vendored from `DietrichGebert/ponytail`, and `skills-lock.json` pins their source commit and hash. `watch` is written here and is not in the lock file.
- Don't edit a vendored `SKILL.md` by hand. When updating a skill, update its entry in `skills-lock.json` in the same commit.
- Keep the skills table in `README.md` in sync when adding or removing a skill.
- Work on a branch and open a pull request; don't push to `main`.
