# Game Ops Skill

A local, cross-agent skill for game operations dashboards. It supports game platform metrics, player feedback summaries, content-account analytics, optimization tracking, and 24-hour review plans.

The package works with Codex, Claude, Workbuddy, and other agents that support Markdown skills. It uses Python 3.9+ standard library scripts and keeps creator state in `~/.game-ops/<profile>/`.

## Install

Import this directory as a skill with `SKILL.md` as the entry point. See [INSTALL.md](INSTALL.md) for host-neutral setup guidance.

## Run

```bash
python3 scripts/board.py init --profile private
python3 scripts/board.py status --profile private
python3 scripts/board.py render --profile private
```

The agent performing a sync must use the creator's authorized platform connection. Missing data remains missing and is never inferred. Player feedback requires explicit verification metadata before it can trigger a notification.
