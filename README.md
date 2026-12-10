# bermuda

A home for Claude Code skills. It vendors the [ponytail](https://github.com/DietrichGebert/ponytail) skills (lazy-senior-dev mode: the smallest change that fully solves the task) into `.claude/skills/`, so any Claude Code session opened on this repo can use them.

## Skills

| Skill | What it does |
|-------|--------------|
| `ponytail` | Smallest complete change; levels lite, full, ultra |
| `ponytail-review` | Review a change for correctness, safety and bloat |
| `ponytail-audit` | One-shot quality audit of a whole repo |
| `ponytail-debt` | List every `shortcut:` comment as a debt ledger |
| `ponytail-gain` | Show ponytail's measured savings |
| `ponytail-help` | Quick reference |
| `watch` | Watch a YouTube video from its transcript and storyboard frames (not vendored; written here) |

Run one with `/<skill-name>`, e.g. `/ponytail-review`.

## Updating

`skills-lock.json` records the source commit and hash of each skill. To update, copy the new `SKILL.md` files into `.claude/skills/<name>/` and update the commit and hash in the lock file.
