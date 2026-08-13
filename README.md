# Hermes Doors

A reusable [Agent Skill](https://agentskills.io/) for Claude Code, Codex, Hermes Agent, and other compatible agent harnesses. It finds one high-fit opportunity and prepares the first move.

Most opportunity tools return a feed. Doors is deliberately stricter: it learns your work, ambitions, constraints, and feedback; searches across speaking, grants, fellowships, festivals, collaborations, advisory roles, RFPs, press, and introductions; verifies the strongest candidates; then gives you one door worth reviewing. If nothing clears the bar, it abstains.

## What a Door contains

- A verified official source and deadline
- Fit analysis based on your actual profile
- Eligibility, effort, rights, fees, and other gotchas
- A recommended next move
- The first outreach or application artifact already drafted
- A simple feedback loop: `Pursue`, `Wrong for me`, or `Never show again`

Doors never sends, applies, registers, spends money, or contacts someone without approval.

## Install

Clone once:

```bash
git clone https://github.com/ijduncan/hermes-doors.git
cd hermes-doors
```

Install for one or more harnesses:

```bash
python scripts/install.py --harness hermes
python scripts/install.py --harness codex
python scripts/install.py --harness claude
python scripts/install.py --harness all
```

The installer copies the full skill package and initializes state under `~/.doors/`. It preserves existing state. Set `DOORS_HOME` to use a different state location.

| Harness | Default user-level skill location |
|---|---|
| Hermes Agent | `~/.hermes/skills/hermes-doors/` |
| Codex | `~/.agents/skills/hermes-doors/` |
| Claude Code | `~/.claude/skills/hermes-doors/` |

The core `SKILL.md` follows the open Agent Skills specification and contains no harness-specific tool calls. Other compatible harnesses can use this repository as a normal skill directory.

## Configure your profile

Edit `~/.doors/profile.md` and add:

- What you have actually done
- What you want more of
- Geography and travel tolerance
- Time and scheduling constraints
- Compensation expectations
- Employer, client, confidentiality, or IP conflicts
- Sources the agent may inspect read-only
- Actions that always require approval

Avoid copying credentials or raw private correspondence into the profile.

## Run it

Invoke the installed skill using your harness's convention:

```text
Claude Code: /hermes-doors Find today's Door.
Codex: $hermes-doors Find today's Door.
Hermes: /hermes-doors Find today's Door.
```

Natural-language invocation also works when the harness supports automatic skill matching: `Find one worthwhile opportunity for me today and prepare the first move.`

## Optional scheduling

Scheduling belongs to the harness rather than the skill. If your harness supports recurring jobs, schedule a daily run with this portable prompt:

```text
Run Hermes Doors. Read the profile, feedback, and history files from DOORS_HOME or ~/.doors. Search broadly but within a time budget. Verify finalists against official sources. Return exactly one high-fit opportunity with the first move drafted, or say "No door worth opening today." Update history. Never send, submit, register, upload, purchase, edit calendars, or contact anyone without explicit approval.
```

Attach or invoke the `hermes-doors` skill according to the scheduler's instructions.

## How it learns

Reply to a result with:

- `Pursue`
- `Wrong for me: too developer-focused`
- `Never show again: pay-to-play awards`

Doors stores concise feedback and applies it to later searches. It does not treat silence as a preference.

## Repository contents

- `SKILL.md`: portable Agent Skills procedure
- `assets/templates/profile.md`: opportunity profile template
- `assets/templates/feedback.md`: feedback state template
- `assets/templates/history.md`: deduplication and outcome history
- `scripts/init_doors.py`: safe, harness-neutral state initializer
- `scripts/install.py`: installer for Claude Code, Codex, and Hermes

## License

MIT
