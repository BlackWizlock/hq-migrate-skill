# hq-migrate

A platform-agnostic skill (macOS / Linux / Windows) for migrating and repairing an AI workspace (HQ) when moving from legacy AI tools to a new AI environment.

## Why This Skill Exists

Migrating or cleaning up an AI workspace by copying dotfiles and folders almost always breaks the setup:
- **Context & instruction overflow:** Loading every MCP server, skill, and agent globally — or letting root rules grow in dated layers — silently truncates instructions or evicts critical roles (like security or QA).
- **Text-only prohibitions & false-green backups:** Guard scripts stay in warn-only mode, miss shell commands, or allow self-modification of configs/hooks; backup scripts exit `0` even when every run fails.
- **Hardcoded paths & broken dependencies:** Scripts, hooks, and MCP configs break due to hardcoded absolute paths, legacy roots, wrong interpreters, or unpinned `npx -y` packages.
- **Scattered skills & unconfigured agents:** Multiple AI tools read stale caches or divergent copies; agents lack native formatting, boundaries, and modular scoping.
- **Broken hooks & Git pollution:** Event names and tool matchers drift across platforms, hooks accumulate `.tmp` files and huge logs, and `node_modules` or `.env` files pollute Git repositories.

`hq-migrate` enforces a strict 4-stage workflow — **Read-Only Audit → Built-In `grill-me` Interview → Modular Repair → Verification (DoD)** — so any AI agent can safely rebuild your HQ without assumptions.

## Install on Another Machine

**Git clone:**
```bash
git clone https://github.com/BlackWizlock/hq-migrate-skill.git
```

**One-file download (macOS / Linux):**
```bash
mkdir -p hq-migrate && curl -fsSL https://raw.githubusercontent.com/BlackWizlock/hq-migrate-skill/main/hq-migrate/SKILL.md -o hq-migrate/SKILL.md
```

**One-file download (Windows PowerShell):**
```powershell
New-Item -ItemType Directory -Force -Path hq-migrate | Out-Null; Invoke-WebRequest -Uri "https://raw.githubusercontent.com/BlackWizlock/hq-migrate-skill/main/hq-migrate/SKILL.md" -OutFile "hq-migrate\SKILL.md"
```

Copy `hq-migrate/` into your AI environment's skills directory (or pass `hq-migrate/SKILL.md` directly to your agent).
