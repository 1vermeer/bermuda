# CLAUDE.md

This repo holds Claude Code skills, not application code. There is nothing to build, install or test.

- Skills live in `.claude/skills/<name>/SKILL.md`. They are vendored from `DietrichGebert/ponytail`; `skills-lock.json` pins each one's source commit and hash.
- Don't edit a vendored `SKILL.md` by hand. When updating a skill, update its entry in `skills-lock.json` in the same commit.
- Keep the skills table in `README.md` in sync when adding or removing a skill.
- Work on a branch and open a pull request; don't push to `main`.
