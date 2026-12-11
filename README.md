# AI HQ Migration & Token Diet Skills

Two platform-agnostic skills (macOS / Linux / Windows) for migrating, repairing, and optimizing an AI workspace (HQ) when moving from legacy AI tools to a new AI environment.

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

---

## Install on Another Machine

**Git clone (both skills):**
```bash
git clone https://github.com/BlackWizlock/hq-migrate-skill.git
```

**One-command download (macOS / Linux):**
```bash
mkdir -p hq-migrate token-diet && \
curl -fsSL https://raw.githubusercontent.com/BlackWizlock/hq-migrate-skill/main/hq-migrate/SKILL.md -o hq-migrate/SKILL.md && \
curl -fsSL https://raw.githubusercontent.com/BlackWizlock/hq-migrate-skill/main/token-diet/SKILL.md -o token-diet/SKILL.md
```

**One-command download (Windows PowerShell):**
```powershell
New-Item -ItemType Directory -Force -Path hq-migrate, token-diet | Out-Null
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/BlackWizlock/hq-migrate-skill/main/hq-migrate/SKILL.md" -OutFile "hq-migrate\SKILL.md"
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/BlackWizlock/hq-migrate-skill/main/token-diet/SKILL.md" -OutFile "token-diet\SKILL.md"
```

Copy `hq-migrate/` and `token-diet/` into your AI environment's skills directory (or pass the `SKILL.md` files directly to your agent).
