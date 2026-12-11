---
name: hq-migrate
description: Platform-agnostic migration and repair protocol for AI workspaces (HQs) moving from legacy AI tools to a new AI environment. Runs a read-only audit, conducts a built-in grill-me interview to map storage structure and architectural decisions, creates .env and path-variable files, removes hardcoded paths/secrets, consolidates skills into the HQ, configures agents, modularizes context, fixes MCP servers, hooks, and schedules, and verifies everything end-to-end. Triggers — "migrate HQ", "fix AI workspace", "consolidate skills", "remove hardcoded paths", "setup agents and MCP after migration", "hq-migrate".
---

# AI HQ Migration & Repair (Platform-Agnostic)

## Why This Skill Exists

When migrating an AI workspace ("HQ") from legacy AI coding tools to a new AI environment, simply copying config folders breaks almost everything:
- **Context budget overflow:** Dumping all MCP servers, skills, and agents into a single global config causes the new AI runtime to silently evict critical roles (such as security or QA) and skills from its context window.
- **Hardcoded paths & broken dependencies:** Legacy scripts, hooks, and MCP configs hardcode user-specific absolute paths, old root directories, or wrong Python/Node interpreters.
- **Scattered skills & misaligned agents:** Skills live in multiple legacy directories with broken links or invalid frontmatter; agents lack clear boundaries, tool permissions, or native formatting.
- **Broken hooks & schedules:** Event names and tool matchers differ across AI platforms, causing lifecycle hooks and background cron/launchd jobs to fail silently.
- **Secret sprawl & Git pollution:** API keys leak into JSON configs, and new AI runtime config files pollute `git status` across project repositories.

This skill gives any AI agent a disciplined, 4-stage engineering protocol to audit the workspace, interview the owner about their exact storage layout (even if no standalone `grill-me` skill is installed), and rebuild the HQ into a clean, modular, verifiable, and platform-independent structure.

---

## Hard Rules
1. **Audit and interview before any edits.** Never delete, move, or overwrite anything until you back up existing global and project configs (into `.backup-pre-migration/`) and complete Stage 2 (`grill-me`) with the owner.
2. **Secret hygiene.** Never print tokens, passwords, or API keys to stdout, chat, or logs. Never hardcode secrets in configs or scripts — move them into `.env` (permissions `600`, gitignored) or a secret manager.
3. **Zero hardcoding.** User home paths, HQ root, projects, knowledge base, scripts, and interpreter paths must be driven by environment variables / a central path-variables file — never hardcoded per script, hook, or config.
4. **Reproducibility.** Syncing skills, agents, modules, and project configs must be automated via reproducible scripts from a single source of truth inside the HQ — never manual copy-pasting.
5. **Evidence over claims.** Never declare the migration complete without verifying every MCP server, hook, skill, agent, `.env` load, and a clean session start.

---

## Stage 1: Full Read-Only Audit
Inspect the HQ workspace, user-level global configs, and the native discovery mechanism of the current AI environment:

1. **Storage structure:** Map the current folder tree — HQ root, personal and client projects, knowledge base / Vault, shared canon (rules, skills, agents, templates), local secrets, caches/backups, and Git repositories (including worktrees and submodules). Flag duplicates, legacy roots, and broken paths.
2. **Hardcoding & environment variables:** Find all hardcoded absolute paths, legacy tool directories, and embedded secrets across scripts, hooks, MCP configs, skills, agents, and instructions.
3. **Instructions & single source of truth:** Locate all root and project instruction files; flag desyncs and references to retired CLIs, commands, or legacy rituals.
4. **MCP servers:** Inventory all MCP definitions across global and project configs. Flag duplicates, broken binary/script paths, missing runtimes/packages (`python`, `node`, etc.), expired tokens, and direct connections bypassing security scopes.
5. **Skills & agents (roles/subagents):** Locate all skills and agent definitions (including those scattered across legacy global folders and individual projects). Check frontmatter validity, duplicate names, broken file/script references, and native format compatibility. Assess total context footprint to ensure critical roles (e.g., security, QA) are not evicted.
6. **Hooks & schedules:** Inventory all hook configs and scripts; verify event names and tool matchers against the current AI environment. Check background schedules (`launchd` / `cron`) for broken paths and legacy CLI calls.
7. **Runtime & Git hygiene:** Check which interpreters are actually invoked by scripts, and whether new AI environment config files pollute `git status` in repositories.

Present a concise audit table: `Component | Issues Found | What Is Blocked`.

---

## Stage 2: Built-In Grill-Me (Storage & Architecture Interview)
Even if no standalone `grill-me` skill is installed, run a focused, structured interview with the owner to resolve every ambiguity uncovered in Stage 1 before making any changes.

**Interview rules:**
- Ask **one question at a time** (or a compact batch only if strictly independent) until all forks are resolved.
- Never ask questions whose answers can be read directly from files or code — check first.
- For each question, provide **2–3 concrete options**, state the trade-offs (risk, maintenance, context cost), and **explicitly mark one option as "Recommended"**.
- Cover at least the following areas (unless already unambiguous from the files):
  1. **Storage structure:** Where the HQ root, personal/client projects, knowledge base (Vault), shared canon (rules, skills, agents), helper scripts/modules, secrets, and backups should physically live; which folders stay in place vs. get consolidated.
  2. **`.env` and path-variables files:** Where the secrets `.env` lives (`600`, gitignored), where the HQ path-variables file and `.env.example` template live, and which standard variables to define (HQ root, projects, Vault, canon, interpreters).
  3. **Instruction source of truth:** Which file is the single editable instruction file, and how to handle legacy entrypoints (relative symlinks, archive, or removal).
  4. **Modularity & context budget:** What stays global (`core`) vs. what moves into project-scoped modules/profiles (e.g., finance, clients/docs, engineering/infra).
  5. **Skills, agents, MCP, and schedules:** What moves into the HQ and stays active, what becomes lazy/profile-scoped, and what gets archived; agent boundaries/permissions and global MCP denylists for destructive tools.

Summarize all agreed decisions (including the target folder map and `.env` schema) in 8–12 lines, get explicit owner approval ("Go ahead"), and only then proceed to Stage 3.

---

## Stage 3: Repair & Build Clean Structure

1. **`.env`, path-variables file, and hardcode removal:**
   - Create the secrets `.env` (`chmod 600`, strictly outside Git), `.env.example` (template without values), and a central path-variables file (auto-loaded by shell, scripts, and hooks).
   - Remove all hardcoded absolute paths and secrets from scripts, hooks, MCP configs, skills, agents, and instructions, replacing them with environment variables and paths relative to the HQ root.
2. **Storage structure & instructions:**
   - Align paths and instructions with the agreed storage map and single source of truth; strip references to retired AI tools and dead commands.
3. **Consolidate skills into the HQ:**
   - Move all scattered skills into one canonical directory inside the HQ, deduplicate, fix broken references, and validate frontmatter.
   - Set up an automated sync script from the HQ canon to the current AI environment's native skill discovery structure.
4. **Configure agents (roles / subagents):**
   - Consolidate and deduplicate all agent definitions inside the HQ canon.
   - Adapt them to the current AI environment's native format with clear responsibilities, boundaries, tool permissions, and modular profile assignment (`core` vs. project profiles) so critical roles are never evicted from context.
5. **Modularity, MCP, and security:**
   - Move domain-specific MCP servers, skills, and agents out of global config into project-scoped modules/profiles, keeping global config lean (`core` only).
   - Build or repair reproducible sync scripts for modules and projects (supporting per-project profile overrides in project metadata).
   - Remove MCP duplicates and broken paths, enable lazy loading (if supported), and route local MCP servers through a unified scoping layer (per-profile `allowlist` + strict global `denylist` for destructive tools).
6. **Hooks & schedules:**
   - Adapt all hooks to native event names and tool matchers of the current AI environment, loading path variables and interpreters without hardcoding.
   - Remove hook dependencies on legacy root directories; update or disable obsolete background schedules.
7. **Git hygiene:**
   - Add `.env`, local AI runtime files, and project plugin/profile files to global `~/.config/git/ignore` and root `.gitignore` so repositories stay clean and secrets cannot leak.

---

## Stage 4: Verification (Definition of Done)
Before reporting completion, verify and prove with facts:
1. **Variables & zero hardcoding:** `.env` and path-variables files exist and load properly; secrets are ignored by Git (`git status` / `git check-ignore`); grep across configs and scripts shows no leftover hardcoded legacy paths.
2. **Configs:** All JSON/TOML/YAML files parse cleanly.
3. **Hooks:** Manual execution of each hook exits with code `0` within its timeout.
4. **MCP:** Every active MCP server starts and responds to `initialize` / `tools/list` without import, path, or auth errors.
5. **Skills & agents:** All skills are consolidated inside the HQ, all required skills and agents are discovered by the current AI environment, with no broken links or context eviction.
6. **Cleanliness:** No broken references to retired tools or deleted paths; `git status` is clean across projects.

Return a concise readiness passport:
- **Done:** Key changes across storage structure, `.env`/path variables, hardcode cleanup, skills, agents, modules, MCP, hooks, and schedules.
- **Verified:** Exact commands run and factual results.
- **Remaining / Blockers:** Only items requiring an owner key, login, or explicit decision.
