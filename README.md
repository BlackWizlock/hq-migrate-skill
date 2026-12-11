# hq-migrate

A platform-agnostic skill for migrating and repairing an AI workspace (HQ) when moving from legacy AI tools to a new AI environment.

## Why This Skill Exists

Migrating an AI workspace by copying dotfiles and folders almost always breaks the setup:
- **Context overflow:** Loading every MCP server, skill, and agent globally silently evicts critical roles (like security or QA) from the context window.
- **Hardcoded paths & broken dependencies:** Scripts, hooks, and MCP configs break due to hardcoded absolute paths, legacy roots, and wrong interpreters.
- **Scattered skills & unconfigured agents:** Skills end up duplicated across old folders; agents lack native formatting, boundaries, and modular scoping.
- **Broken hooks & leaked secrets:** Event names and tool matchers change between AI tools, while `.env` files and runtime configs pollute Git repositories.

`hq-migrate` enforces a strict 4-stage workflow — **Read-Only Audit → Built-In `grill-me` Interview → Modular Repair → Verification (DoD)** — so any AI agent can safely rebuild your HQ without assumptions.

## Install on Another Machine

```bash
git clone https://github.com/BlackWizlock/hq-migrate-skill.git
```

Copy `hq-migrate/` into your AI environment's skills directory (or pass `hq-migrate/SKILL.md` directly to your agent).

Quick one-file download without `git`:

```bash
mkdir -p hq-migrate && curl -fsSL https://raw.githubusercontent.com/BlackWizlock/hq-migrate-skill/main/hq-migrate/SKILL.md -o hq-migrate/SKILL.md
```
