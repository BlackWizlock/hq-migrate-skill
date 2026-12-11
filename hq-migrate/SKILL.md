---
name: hq-migrate
description: Platform-agnostic migration and repair protocol for AI workspaces (HQs) on macOS, Linux, or Windows moving from legacy AI tools to a new AI environment. Runs a read-only audit (storage, backups, guardrails, instruction budget, MCP, skills, agents, hooks, Git), conducts a built-in grill-me interview, creates .env and path-variable files, removes hardcoding, compresses root rules into a map, consolidates skills and agents, pins MCP versions, enforces real guardrails, and verifies everything end-to-end. Triggers — "migrate HQ", "fix AI workspace", "consolidate skills", "remove hardcoded paths", "setup agents and MCP after migration", "hq-migrate".
---

# AI HQ Migration & Repair (Platform-Agnostic, macOS / Linux / Windows)

## Why This Skill Exists

When migrating or cleaning up an AI workspace ("HQ") across AI coding tools and platforms, simply copying config folders breaks almost everything:
- **Context & instruction budget overflow:** Dumping all MCP servers, skills, and agents globally — or letting root instruction files grow via dated layers — silently truncates rules or evicts critical roles (such as security or QA).
- **Text-only prohibitions & false-green backups:** Rules say "do not delete" or "daily backup works", while guard scripts run in warn-only mode, miss shell commands, allow self-modification of configs/hooks, and backup scripts exit `0` even when every run fails.
- **Hardcoded paths & broken dependencies:** Legacy scripts, hooks, and MCP configs hardcode user-specific absolute paths, old root directories, wrong Python/Node interpreters, or unpinned `npx -y` packages.
- **Scattered skills & misaligned agents:** Multiple AI environments read different copies or stale caches of skills; agents lack clear boundaries, tool permissions, or native formatting.
- **Broken hooks & Git pollution:** Event names and tool matchers drift across platforms (or mismatch actual tool names in logs), hooks bloat logs/`.tmp` files, and `node_modules` or runtime configs pollute Git repositories.

This skill gives any AI agent a disciplined, 4-stage engineering protocol to audit the workspace, interview the owner about their exact storage layout (even if no standalone `grill-me` skill is installed), and rebuild the HQ into a clean, modular, verifiable, and platform-independent structure.

---

## Hard Rules
1. **Audit and interview before any edits.** Never delete, move, or overwrite anything until you back up existing global and project configs (into `.backup-pre-migration/`) and complete Stage 2 (`grill-me`) with the owner.
2. **Secret hygiene.** Never print tokens, passwords, or API keys to stdout, chat, or logs. Never hardcode secrets in configs or scripts — move them into `.env` (`chmod 600` on macOS/Linux; restricted user-only NTFS ACL on Windows; strictly outside Git) or a secret manager.
3. **Zero hardcoding.** User home paths, HQ root, projects, knowledge base, scripts, and interpreter paths must be driven by environment variables / a central path-variables file — never hardcoded per script, hook, or config.
4. **Enforcement over prose.** Critical safety prohibitions (destructive deletes, external sends, self-modifying agent configs/hooks) must be enforced by runtime sandboxing/permissions and blocking hooks — never treated as safe just because they are written in Markdown.
5. **Reproducibility & evidence.** Syncing skills, agents, modules, and project configs must be automated via reproducible scripts from a single source of truth. Never declare the migration complete without factual verification of every MCP server, hook, guardrail, backup status, skill, agent, `.env` load, and clean session start.

---

## Stage 1: Full Read-Only Audit
Inspect the HQ workspace, user-level global configs, OS environment (macOS / Linux / Windows), and the native discovery mechanism of the current AI environment:

1. **Storage structure & OS limits:** Map the current folder tree — HQ root, personal and client projects, knowledge base / Vault, shared canon (rules, skills, agents, templates), local secrets, caches/backups, and Git repositories (including worktrees and submodules). Flag duplicates, legacy roots, broken paths, and (on Windows) paths exceeding 240 characters.
2. **Backups & exit-code honesty:** Inspect backup scripts, logs, and scheduler history (`launchd`, `cron`, or Windows Task Scheduler). Verify whether real backups actually succeed (catch false-green `exit 0` on unreachable targets/NAS) and whether AI profiles/configs are included in backups.
3. **Guardrails & enforcement:** Check whether safety hooks run in `block` or `warn/report` mode, whether `PreToolUse` actually fires in logs, whether shell commands (Bash/PowerShell) are checked alongside file tools, whether the agent can edit its own hooks/settings, and whether `sandbox_mode` / `approval_policy` (or overly broad `always allowed` permissions) are properly restricted.
4. **Instructions & budget (`<= 20,000 tokens` cap):** Locate all root and project instruction files. Measure total incoming instruction footprint (root chain + auto-loaded context + hook injections + active skill/agent headers + eager MCP schemas + mandatory pre-task playbooks) against the **20,000-token hard cap** (using ~2.0 chars/token for Cyrillic, ~3.8 for English) and platform byte limits (e.g., 32 KiB). Flag desynced root files, stacked dated layers/contradictions, procedures sitting in root rules instead of skills, and mismatches between documented settings (e.g., model/policies) and actual JSON/TOML configs.
5. **Hardcoding & environment variables:** Find all hardcoded absolute paths, legacy tool directories, and embedded secrets across scripts, hooks, MCP configs, skills, agents, and instructions.
6. **MCP servers:** Inventory all MCP definitions across global and project configs. Flag duplicates, broken binary/script paths, unpinned packages (e.g., `npx -y` without version), missing runtimes/packages, expired tokens, and direct connections bypassing security scopes.
7. **Skills & agents (roles/subagents):** Locate all skills and agent definitions across central folders, legacy global directories, plugin caches, and projects. Check frontmatter validity, duplicate names, version drift (stale cache vs. canon), broken file/script references, and context footprint so critical roles (e.g., security, QA) are not evicted.
8. **Hooks, schedules & overhead:** Verify event names and tool matchers against actual tool names observed in logs (catch subtle mismatches like single vs. double underscores) and OS quoting rules. Check hook overhead (excessive token injection, huge rewritten logs, `.tmp` accumulation) and background schedules (`launchd` / `cron` / Windows Task Scheduler) for broken paths or legacy CLI calls.
9. **Runtime & Git hygiene:** Check which interpreters are invoked by scripts, whether `node_modules`, logs, or `.tmp` files are tracked in Git, and whether new AI runtime config files pollute `git status` across repositories.

Present a concise audit table: `Component | Issues Found | Severity | What Is Blocked`.

---

## Stage 2: Built-In Grill-Me (Storage & Architecture Interview)
Even if no standalone `grill-me` skill is installed, run a focused, structured interview with the owner to resolve every ambiguity uncovered in Stage 1 before making any changes.

**Interview rules:**
- Ask **one question at a time** (or a compact batch only if strictly independent) until all forks are resolved.
- Never ask questions whose answers can be read directly from files or code — check first.
- For each question, provide **2–3 concrete options**, state the trade-offs (risk, maintenance, context cost), and **explicitly mark one option as "Recommended"**.
- Cover at least the following areas (unless already unambiguous from the files):
  1. **Storage structure:** Where the HQ root, personal/client projects, knowledge base (Vault), shared canon (rules, skills, agents), helper scripts/modules, secrets, and backups should physically live; which folders stay in place vs. get consolidated.
  2. **`.env` and path-variables files:** Where the secrets `.env` lives (outside Git, restricted permissions), where the HQ path-variables file and `.env.example` template live, and which standard variables to define (HQ root, projects, Vault, canon, interpreters).
  3. **Instruction source of truth & pruning:** Which file is the single editable instruction file, how to handle legacy entrypoints (relative symlinks, `@import`, archive, or removal), and how aggressively to compress root rules into a concise map (~100–150 lines).
  4. **Guardrails & backups:** Which destructive/external actions must be hard-blocked (not warn-only), confirming removal of self-modification access to agent configs/hooks, and how to fix/verify backups (including AI profiles).
  5. **Modularity, skills, agents, MCP, and schedules:** What stays global (`core`) vs. project-scoped profiles (e.g., finance, clients/docs, engineering/infra); which skills, agents, MCP servers, and schedules stay active, move to lazy/profile mode, or get archived.

Summarize all agreed decisions (including the target folder map and `.env` schema) in 8–12 lines, get explicit owner approval ("Go ahead"), and only then proceed to Stage 3.

---

## Stage 3: Repair & Build Clean Structure

1. **Backups & exit-code integrity (fix first if broken):**
   - Repair backup scripts/schedules so unreachable targets return non-zero exit codes and clearly separate `copied`, `skipped`, and `error` states. Ensure AI profiles/configs are covered by backups (or explicitly documented if handled separately).
2. **Guardrails & enforcement:**
   - Enforce real blocking (`block` mode) for destructive/high-risk actions after testing both allowed and denied synthetic cases.
   - Cover both file tools and shell commands (Bash/PowerShell), block self-modification of agent configs/hooks, and explicitly configure `sandbox_mode` and `approval_policy`.
3. **`.env`, path-variables file, and hardcode removal:**
   - Create the secrets `.env` (restricted permissions: `chmod 600` on macOS/Linux, user-only NTFS ACL on Windows; strictly outside Git), `.env.example` (template without values), and a central path-variables file (auto-loaded by shell/PowerShell, scripts, and hooks).
   - Remove all hardcoded absolute paths and secrets from scripts, hooks, MCP configs, skills, agents, and instructions, replacing them with environment variables and paths relative to the HQ root.
4. **Storage structure & root instructions as a map (`<= 20,000 tokens` total incoming cap):**
   - Align paths with the agreed storage map and single source of truth; strip references to retired AI tools and dead commands.
   - Compress the root instruction file into a clean map (~100–150 lines, `<= 2,500–3,000 tokens`: invariant rules + task-routing table), collapsing stacked dated revisions into one current policy, moving multi-step procedures into skills/playbooks, and archiving superseded decisions. Reconcile any conflicts between prose rules and JSON/TOML settings.
   - Apply the companion `token-diet` skill if total pre-task incoming instructions exceed **20,000 tokens** (enforcing progressive disclosure, lazy MCP, modular profiles, and capped hook injections).
5. **Consolidate skills into the HQ:**
   - Move all scattered skills into one canonical directory inside the HQ, deduplicate, fix broken references, and validate frontmatter.
   - Replace stale plugin caches/manual copies with an automated sync script (or symlinks where supported) from the HQ canon to the current AI environment's native discovery structure.
6. **Configure agents (roles / subagents):**
   - Consolidate and deduplicate all agent definitions inside the HQ canon.
   - Adapt them to the current AI environment's native format with clear responsibilities, boundaries, tool permissions, and modular profile assignment (`core` vs. project profiles) so critical roles are never evicted from context.
7. **Modularity, MCP, and security:**
   - Move domain-specific MCP servers, skills, and agents out of global config into project-scoped modules/profiles, keeping global config lean (`core` only).
   - Build or repair reproducible sync scripts for modules and projects (supporting per-project profile overrides in project metadata).
   - Remove MCP duplicates and broken paths, **pin exact package versions** (no unpinned `npx -y` / `uvx`), enable lazy loading (if supported), and route local MCP servers through a unified scoping layer (per-profile `allowlist` + strict global `denylist` for destructive tools).
8. **Hooks & schedules:**
   - Adapt all hooks to native event names, exact observed tool matchers, and OS quoting rules; load path variables and interpreters without hardcoding.
   - Eliminate hook bloat (cap injected context, stop `.tmp` accumulation, keep logs bounded/outside Git). Remove dependencies on legacy roots; update or disable obsolete background schedules (`launchd` / `cron` / Windows Task Scheduler).
9. **Git hygiene:**
   - Exclude `.env`, `node_modules`, hook logs, `.tmp` artifacts, and local AI runtime/profile files via global Git ignore and root `.gitignore` so repositories stay clean and secrets cannot leak.

---

## Stage 4: Verification (Definition of Done)
Before reporting completion, verify and prove with facts:
1. **Backups & guardrails:** Backup status is verified (or explicitly marked `BLOCKED` if remote target/NAS is physically offline); guardrails pass both allowed and blocked synthetic tests (file tools + shell) and `PreToolUse` is confirmed firing.
2. **Variables & zero hardcoding:** `.env` and path-variables files exist and load properly; secrets are ignored by Git (`git status` / `git check-ignore`); grep across configs and scripts shows no leftover hardcoded legacy paths.
3. **Configs & 20K instruction budget:** All JSON/TOML/YAML files parse cleanly; total incoming instruction footprint is verified **`<= 20,000 tokens`** and within platform byte limits with no contradictory layers.
4. **Hooks:** Manual execution of each hook exits with code `0` within its timeout and matches actual tool names cleanly.
5. **MCP:** Every active MCP server uses pinned versions, starts cleanly, and responds to `initialize` / `tools/list` without import, path, or auth errors (distinguishing registered tools from live external app connections).
6. **Skills & agents:** All skills are consolidated inside the HQ, synced without stale caches, and all required skills and agents are discovered by the current AI environment without context eviction.
7. **Cleanliness:** No broken references to retired tools or deleted paths; `git status` is clean across projects (no `node_modules`/`.tmp`/runtime junk).

Return a concise readiness passport:
- **Done:** Key changes across backups, guardrails, storage structure, `.env`/path variables, hardcode cleanup, root rules, skills, agents, modules, MCP, hooks, schedules, and Git hygiene.
- **Verified:** Exact commands run and factual results.
- **Remaining / Blockers:** Only items requiring an owner key, login, unreachable hardware/NAS, or explicit decision.
