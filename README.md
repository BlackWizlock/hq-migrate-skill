[English](README.md) · [Русский](README.ru.md) · [Contributing](CONTRIBUTING.md) · [MIT](LICENSE)

![AI HQ Skills · five portable skills for AI agents](docs/cover.svg)

# AI HQ Skills

**When your agent makes the same mistake twice, what should change?** Start with the correction, check which instructions the agent actually saw, and test the fix in a fresh chat.

Five Markdown skills for maintaining an AI workspace across tools. Start with one file. Keep your own folders, naming conventions and approval rules.

[Try Axis Learn](#try-axis-learn) · [Choose a skill](#choose-a-skill) · [Install](#install) · [Report a case](https://github.com/BlackWizlock/hq-migrate-skill/issues/new?template=skill-feedback.md)

## Try Axis Learn

Open [**axis-learn/SKILL.md**](axis-learn/SKILL.md), copy its contents into a fresh chat and add this fictional example. No repository access required.

```text
Use Axis Learn. Read only this message.
Our report says the task is due on May 12.
The table says "Meeting: May 12" and "Due: [blank]".
We already have a rule to mark missing deadlines as unknown.
What should change? Don't edit files.
```

**A useful answer** would flag the unsupported date and check the field mapping and active rule before suggesting another instruction. Here is how to tell whether the fix worked.

| New input | Expected result |
|---|---|
| Meeting on May 14, deadline blank | Deadline unknown |
| Meeting and deadline both on May 14 | Keep May 14 |
| The export omits the deadline column | Report that the deadline cannot be verified |

The third case catches a subtle failure. An agent that never saw a column cannot tell whether its cells were empty.

## Choose a skill

| Start here if… | Skill | What to look for | File language |
|---|---|---|---|
| You keep correcting the same answer | [axis-learn](axis-learn/SKILL.md) | One proposed change, evidence and a counterexample | EN |
| The agent seems to ignore your rules | [hq-grill-and-optimize](hq-grill-and-optimize/SKILL.md) | A visibility check and a comparison of missing or conflicting instructions | RU |
| A new chat starts with too much context | [token-diet](token-diet/SKILL.md) | A breakdown of the initial token budget and a reduction plan | EN |
| You are moving to a different tool or machine | [hq-migrate](hq-migrate/SKILL.md) | A read-only audit, repair plan and verification steps | EN |
| You want to review a week of work | [hq-weekly-review](hq-weekly-review/SKILL.md) | A review of recurring failures, stale guidance and three decisions | RU |

These are instructions for an agent. Its access to files, tools, history and token counts depends on the host. Ask it to respond in your language. Start with fictional data and limit access to one folder. Some workflows include writes or web research, so review each file before enabling it.

## Install

**One skill.** Download its `SKILL.md` from the table. Create the matching folder only if it does not already exist. For example, put Axis Learn at `.agents/skills/axis-learn/SKILL.md` in the project. Keep a previous installation intact until you have compared versions.

<details>
<summary>Download the standalone skill from a terminal</summary>

Run from the intended project root. Both examples stop if the skill directory already exists. Review the downloaded file before using it.

**macOS / Linux**

```sh
mkdir -p .agents/skills && mkdir .agents/skills/axis-learn && \
  curl -fsSL https://raw.githubusercontent.com/BlackWizlock/hq-migrate-skill/main/axis-learn/SKILL.md -o .agents/skills/axis-learn/SKILL.md
```

**Windows PowerShell**

```powershell
$folder = ".agents/skills/axis-learn"
if (New-Item -ItemType Directory -Path $folder -ErrorAction Stop) {
    Invoke-WebRequest -Uri "https://raw.githubusercontent.com/BlackWizlock/hq-migrate-skill/main/axis-learn/SKILL.md" -OutFile "$folder/SKILL.md"
}
```

</details>

**All five.** Clone once, then copy the skill folders you want into the host's skills directory. Cloning alone does not activate them.

```sh
git clone https://github.com/BlackWizlock/hq-migrate-skill.git
```

| Host | How to call Axis Learn after discovery |
|---|---|
| [Antigravity](https://antigravity.google/docs/skills/) | `/axis-learn` in the selected workspace. The built-in `/learn` stays separate |
| [Codex CLI or IDE](https://developers.openai.com/codex/skills/) | `$axis-learn` in the selected repository |
| Other chat tools | Provide the file explicitly and ask the agent to follow it |

Open a fresh session and check the skill selector. If discovery fails, use the copy-and-paste route above. A manual run only confirms that the instructions work in the supplied context.

### Get more from Axis Learn

- `deep` compares selected episodes and separates repeated exports from independent observations.
- `audit` checks the rules you selected for conflicts and duplicates.
- `verify` checks the next comparable task and keeps unknown results separate.
- `share` prepares a fictional example for someone else to reproduce.

The standalone skill needs no Python. The optional [checker](axis-learn/scripts/check.py) uses the Python standard library to classify field states, count outcomes and fingerprint proposed edits. It takes JSON on stdin and writes results to stdout. It never applies an edit. See the [tests](tests/test_axis_learn.py) for runnable examples.

## Help improve the skills

Have a case where a skill made the wrong call? [Send a small fictional example](https://github.com/BlackWizlock/hq-migrate-skill/issues/new?template=skill-feedback.md) with the expected decision and one exception. Translations and corrections to host-specific instructions are welcome. [Contribution guide](CONTRIBUTING.md) · [MIT license](LICENSE).
