---
name: token-diet
description: Platform-agnostic token-reduction and context-budget optimization skill for AI workspaces (HQs). Enforces a strict hard cap of <= 20,000 tokens for the entire incoming instruction bundle (root rules, auto-injected context, hooks, skill/agent metadata, MCP schemas, and pre-task playbooks) before reading actual task materials. Measures token footprint before/after, eliminates rule bloat, hook tax, and eager MCP overload, and verifies compliance without losing mandatory safety gates. Triggers — "reduce tokens", "token diet", "optimize context budget", "20k token limit", "instructions too big", "снизить токенизацию", "лимит токенов".
---

# Token Diet & 20K Incoming Instruction Cap (Platform-Agnostic)

## Why This Skill Exists

Over time, AI workspaces accumulate bloated instruction chains: dated rule layers, duplicated policies, verbose playbooks, eager MCP schemas, and chatty hooks that re-inject thousands of tokens on every turn. In practice, an agent often burns **50,000–75,000 tokens of rules** before reading a single project file — which degrades instruction adherence, triggers silent truncation, evicts critical roles (like security/QA), and wastes quota and latency.

This skill enforces a **hard ceiling of `<= 20,000 tokens`** for the total incoming instruction bundle on session start and on any standard task route prior to loading actual task files, while preserving 100% of mandatory safety gates and verification standards.

---

## Hard Budget Rules
1. **Strict 20,000-token ceiling:** Total pre-task instruction footprint (`root instruction chain + global/project auto-loaded context + hook injections + active skill/agent headers + eager MCP tool schemas + mandatory route playbooks`) MUST be **`<= 20,000 tokens`**.
2. **Accurate tokenization math:** Never assume English token ratios for non-Latin scripts. Use a real tokenizer when available; otherwise use conservative estimates:
   - Cyrillic / non-Latin text: **~2.0 chars per token** (20,000 tokens ≈ 40,000 chars max).
   - Latin / English / code: **~3.8 chars per token** (20,000 tokens ≈ 76,000 chars max).
   - Mixed Cyrillic + Markdown/JSON: **~2.2–2.5 chars per token**.
3. **Never drop safety to save tokens:** Hard prohibitions, security boundaries, and release/verification gates must stay intact — compress prose, deduplicate, and move enforcement into blocking hooks rather than deleting requirements.
4. **One-in, one-out anti-bloat rule:** Every rule added to root instructions must state the concrete failure it prevents (1 line) and replace/merge obsolete rules instead of stacking dated layers. If adding a rule pushes the bundle over 20,000 tokens, prune or offload first.

---

## Stage 1: Baseline Token Audit (Read-Only)
Measure the exact pre-task token footprint across all 6 layers before changing anything:

1. **Root instruction chain:** All auto-loaded global + workspace + project instruction files (sum bytes, lines, and estimated/measured tokens). Check platform byte/character limits (e.g., 32 KiB caps).
2. **Auto-loaded context & tables of contents:** Indexes, main context files, and project registers read at session start.
3. **Hook injections ("hook tax"):** Measure what `SessionStart`, `UserPromptSubmit`, and `PostToolUse` inject into context on every session and every turn. Flag uncapped context injection (e.g., `additionalContextLimit: 0`) or repeated file-list reminders.
4. **Skills & agents metadata:** Count all globally active skills and subagent descriptions loaded into the system prompt.
5. **MCP tool schemas:** Count eager MCP servers and total exposed tool definitions loaded upfront.
6. **Mandatory route playbooks:** Pick 3 representative task routes (e.g., document/proposal, code change, operational query) and sum all playbooks/rules required *before* reading the task's actual files.

Output a baseline table: `Layer | Files / Count | Chars | Est. Tokens | Share % | Main Bloat Source`.

---

## Stage 2: Optimization Levers (Bring Total <= 20,000 Tokens)
Apply levers in order of highest token savings per unit of effort:

1. **Compress root instructions into a Map (`<= 2,500–3,000 tokens`, ~100–150 lines):**
   - Collapse stacked dated revisions into a single current policy; move superseded history into a changelog/archive.
   - Keep only invariant rules + a compact routing table (`Task type -> Playbook / Skill to read`).
   - Move multi-step procedures, tool tutorials, and domain workflows out of root files into on-demand skills.
2. **Enforce Progressive Disclosure (Load on Demand):**
   - Split monolithic playbooks (10K–20K+ tokens) into a short triggerable summary/checklist + deep reference sections read only when needed.
   - Keep skill descriptions concise (100–300 chars) with explicit triggers and clear negative boundaries ("NOT for...").
3. **Modularize Profiles & Make MCP Lazy:**
   - Keep only `core` MCP servers, skills, and agents loaded globally; move domain modules (finance, clients, engineering, infra) into project-scoped profiles.
   - Switch MCP servers to lazy tool loading (if supported) and trim unused tools via an explicit allowlist.
4. **Eliminate the Hook Tax:**
   - Remove redundant full-file re-injections on every session/turn; inject only short deltas or pointers.
   - Set a strict upper bound on hook-injected context (never leave `additionalContext` uncapped).
   - Keep enforcement hooks silent on success (return output only on block/warning).
5. **Deduplicate & Tighten Prose:**
   - Eliminate duplicate copies of the same rule across root files, main context, skills, and playbooks — point to one canonical source.
   - Replace verbose explanations, filler phrasing, and decorative formatting with crisp imperative bullets and compact tables.
6. **Search-First Instead of Full-File Reads:**
   - Instruct agents to query knowledge bases, logs, and large docs via search (`ripgrep`, BM25/hybrid search, targeted line ranges) instead of reading entire directories or transcripts upfront unless explicitly required.

---

## Stage 3: Verification (Definition of Done)
Before claiming completion, prove with measurements:
1. **Hard cap met:** Re-run the exact same 6-layer measurement from Stage 1. Confirm total incoming instruction footprint is **`<= 20,000 tokens`** (with conservative Cyrillic/mixed tokenization if applicable) and within platform byte caps.
2. **Zero safety regression:** Confirm all mandatory security rules, guardrails, and verification gates are still present and reachable.
3. **Route smoke test:** Simulate 3 representative task routes and confirm the agent locates the right playbook/skill on demand without loading unrelated rules.
4. **Before/After report:** Present a concise table comparing `Before vs. After` (chars, tokens, % reduction) per layer and total.
