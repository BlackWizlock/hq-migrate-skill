# AI HQ Skills Kit (Migration, Grill & Optimize, Token Diet, Weekly Review)

Four platform-agnostic skills (macOS / Linux / Windows) for building, auditing, optimizing, and maintaining an AI workspace (HQ) in any modern AI environment (Antigravity, Codex, Claude Code, Cursor, etc.).

## Included Skills

### 1. `hq-migrate` (`hq-migrate/SKILL.md`)
Full 4-stage migration and repair protocol (**Read-Only Audit → Built-In `grill-me` Interview → Modular Repair → Verification (DoD)**):
- **Storage & OS hygiene:** Maps your real folder structure via built-in `grill-me` (works even without a standalone `grill-me` skill), handles macOS/Linux/Windows specifics (PowerShell, Task Scheduler, NTFS ACL, 240-char path limit).
- **Real backups & guardrails:** Catches false-green `exit 0` backups, enforces real blocking guardrails (file tools + Bash/PowerShell), blocks self-modification of agent configs/hooks.
- **Zero hardcoding:** Creates `.env` (outside Git) and a central path-variables file; removes hardcoded paths and secrets.
- **Skills, agents, MCP & hooks:** Consolidates skills into the HQ, configures agents, pins MCP versions (no unpinned `npx -y`), scopes tools, aligns hook matchers with actual logs, and cleans Git (`node_modules`, `.tmp`, runtime configs).

### 2. `token-diet` (`token-diet/SKILL.md`)
Dedicated token-reduction and context-budget skill with a **hard cap of `<= 20,000 tokens`** for the entire incoming instruction bundle (root rules + auto-loaded context + hook injections + skill/agent metadata + eager MCP schemas + mandatory pre-task playbooks):
- Measures exact `Before vs. After` token footprint across all 6 layers (using accurate Cyrillic/mixed tokenization math).
- Compresses root rules into a ~100–150 line map, enforces progressive disclosure, modularizes profiles/lazy MCP, eliminates hook token tax, and prevents future bloat with a one-in/one-out rule.

### 3. `hq-grill-and-optimize` (`hq-grill-and-optimize/SKILL.md`)
Interactive grilling, rule systematization, detokenization, and AI cost-reduction workflow (**Visibility Smoke-Check → Owner `grill-me` Interview → Unified Rulebook & Gap Verification → Detokenization & Cost Levers → Before/After DoD**):
- Checks what folder, rules, skills, and MCP tools the agent *actually* sees (catching hidden rules and scope leaks).
- Runs a structured owner interview to separate **Instructions / Knowledge Base / Projects**, lock security red lines, and turn recurring routines into reusable skills.
- Extracts scattered rules from notes/transcripts into one unified Rulebook and presents a **"Missing / Extra / Proposed / Expected Result"** verification table before touching files.
- Enforces `<= 20,000` incoming tokens, search-first retrieval (BM25/ripgrep instead of full-folder reads), prefix-cache stability, and model/effort routing to cut API spend.

### 4. `hq-weekly-review` (`hq-weekly-review/SKILL.md`)
Platform-agnostic weekly AI HQ review (**Read-Only Fact Collection → 14-Day AI Trends Scan → Structured Report → 3 Owner Yes/No Decisions**):
- Audits rule sizes/limits, owner corrections and repeated failures across the last 7 days, knowledge-base hygiene (broken links, orphans, stale docs), skills older than 30 days (`updated:`), and stale Git branches/statuses.
- Scans recent AI tooling & token-efficiency trends without leaking any private or client data.
- Saves a structured report to `_output/weekly-review/<YYYY-MM-DD>.md` and returns concise metrics + 3 actionable Yes/No decisions without modifying rules automatically.

---

## Install on Another Machine

**Git clone (all 4 skills):**
```bash
git clone https://github.com/BlackWizlock/hq-migrate-skill.git
```

**One-command download (macOS / Linux):**
```bash
mkdir -p hq-migrate token-diet hq-grill-and-optimize hq-weekly-review && \
curl -fsSL https://raw.githubusercontent.com/BlackWizlock/hq-migrate-skill/main/hq-migrate/SKILL.md -o hq-migrate/SKILL.md && \
curl -fsSL https://raw.githubusercontent.com/BlackWizlock/hq-migrate-skill/main/token-diet/SKILL.md -o token-diet/SKILL.md && \
curl -fsSL https://raw.githubusercontent.com/BlackWizlock/hq-migrate-skill/main/hq-grill-and-optimize/SKILL.md -o hq-grill-and-optimize/SKILL.md && \
curl -fsSL https://raw.githubusercontent.com/BlackWizlock/hq-migrate-skill/main/hq-weekly-review/SKILL.md -o hq-weekly-review/SKILL.md
```

**One-command download (Windows PowerShell):**
```powershell
New-Item -ItemType Directory -Force -Path hq-migrate, token-diet, hq-grill-and-optimize, hq-weekly-review | Out-Null
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/BlackWizlock/hq-migrate-skill/main/hq-migrate/SKILL.md" -OutFile "hq-migrate\SKILL.md"
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/BlackWizlock/hq-migrate-skill/main/token-diet/SKILL.md" -OutFile "token-diet\SKILL.md"
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/BlackWizlock/hq-migrate-skill/main/hq-grill-and-optimize/SKILL.md" -OutFile "hq-grill-and-optimize\SKILL.md"
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/BlackWizlock/hq-migrate-skill/main/hq-weekly-review/SKILL.md" -OutFile "hq-weekly-review\SKILL.md"
```

Copy the skill folders (`hq-migrate/`, `token-diet/`, `hq-grill-and-optimize/`, `hq-weekly-review/`) into your AI environment's skills directory (or pass any `SKILL.md` file directly to your agent).
