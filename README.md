# Agent Engineering Playbook

![A planner bounds the request, an independent reviewer checks the change and a handoff records the next safe action.](docs/overview.svg)

How I split work between coding agents, keep decisions across sessions and check the result before shipping. Start with one small feature. The examples use a fictional bookmark app and work without an account.

## Try the workflow

1. Read [the worked example](examples/bookmarks.md). One small request produces a decision, a failing check, a patch and a handoff.
2. Copy only the templates you want into an empty project folder. Keep local notes out of Git until you have reviewed them.
3. Use the [planning skill](skills/plan/SKILL.md) to separate approved work from ideas. Give each writer its own checkout and a short [task brief](templates/brief.md).
4. Hand the original request and proposed diff to the [review skill](skills/review/SKILL.md). Record the evidence with the [handoff skill](skills/handoff/SKILL.md).

These are portable Markdown instructions. Read each skill directly or copy its entire folder into an unused skill location in your agent host. Installing a skill grants no permission to use paid services or publish code.

## What I decide before adding an agent

| Situation | My default | Evidence to collect |
| --- | --- | --- |
| One small edit | Keep it in the current chat | Focused test or rendered change |
| Independent research | Separate read-only workers | Sources, conflicting evidence, unanswered questions |
| Multiple writers | One bounded change and worktree per writer | File ownership and integration order |
| Ambiguous or risky change | Strong independent reviewer | Reproduction, rollback and residual risk |
| Long unattended task | Named checkpoints and a stopping rule | Last verified state and first unfinished action |

I spend more reasoning on decisions that are expensive to reverse. A fast model can locate callers. A stronger one should check assumptions where the answer could affect money, data or permissions. I keep that choice independent from the number of workers.

## The operating notes

- [Work allocation and resource budgets](guides/dispatch.md)
- [Project memory and approvals](guides/memory.md)
- [Independent verification and visual review](guides/verification.md)
- [Reusable handoff](templates/handoff.md) and [decision record](templates/decision.md)

## Companion tools

The playbook works on its own. [Crossflow](https://github.com/Sherif-Aboulnasr/crossflow) coordinates multiple providers. [Goal Ledger](https://github.com/Sherif-Aboulnasr/goal-ledger) handles competing claims. [Gate First](https://github.com/Sherif-Aboulnasr/gate-first) runs independent checks. [Agents Sync](https://github.com/Sherif-Aboulnasr/agents-sync) keeps one copy of the rules. [Heavy Run](https://github.com/Sherif-Aboulnasr/heavy-run) plans scarce compute.

## Maintain the kit

Run `python3 check.py` to validate local references, example files and skill metadata. The check uses only the standard library. Review any instructions you import and never publish raw chat logs, real customer records, machine inventories or access details.
