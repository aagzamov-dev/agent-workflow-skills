---
name: model-router
description: Route nontrivial implementation, large or high-risk tasks, explicit reviews and requested delegation. Skip simple questions, routine advice and trivial low-risk edits.
---

# Model Router

Keep the selected parent in charge of decisions, integration and verification. Respect explicit model, effort, budget and delegation choices. Do not change client settings or switch the parent. Reuse current instructions in session. Reload after updates or context loss.

## Choose the smallest useful route

Classify each task afresh. A question, routine plan or tiny low-risk edit stays with the parent. Skip model lookup and cache access until a handoff is needed. Before deciding who implements nontrivial code, read or reuse the active client's pairing even without installed profiles. If the parent family is unknown, do not guess it.

| Work | Route |
| --- | --- |
| Simple isolated work worth delegating | One light worker, unless the client pairing calls for an implementation worker |
| Ordinary implementation | Follow the client pairing. Parent checks the diff and behavior |
| Large or high-risk change | Parent owns the outcome. Use one independent strong reviewer after checks |
| Explicit review, even plain "review" | Parent gathers evidence, then a strong reviewer assesses it unless the user specifies another reviewer or self-review |

Large work has substantial interacting behavior, cross-module contracts, or a change set too complex for a reliable focused parent check. Many mechanical edits alone do not make work high risk. High-risk examples include authentication/authorization, sensitive data, destructive operations, persistence/migrations, signing/updaters, public compatibility, and difficult concurrency or recovery. A one-line change can qualify. Do not reduce review strength merely because the parent is already a strong model or the client is in a different mode; permission and read-only restrictions still apply.

Parent planning is the default at every size. Use a strong planner only for an unresolved consequential architecture or migration decision that the parent cannot adequately resolve, or when explicitly requested. Size alone does not require a planner. Never invoke a strong planner for routine planning or tiny edits automatically.

## Resolve roles only for the active client

Read only the active host reference, [Codex](references/codex.md) or [Claude Code](references/claude.md), before deciding the route. Never infer the client from repository files or pass another provider's model names. Keep the latest supported stable model in each family where available. Honor exact user pins. If discovery fails, use a known compatible same-provider equivalent only when model choice is delegated and disclose it. Ask before changing an explicit model or downgrading a required review. Never substitute self-review silently.

Choose worker effort per assignment. Use low for a local, mechanical change with clear tests, medium for ordinary logic, debugging or several interacting files, and high only for genuine ambiguity, sensitive boundaries or hard recovery. Escalate on evidence and respect supported levels. Do not cache effort, delegation decisions or prior task risk.

## Keep handoffs economical

- Do not delegate merely to use a cheaper model. Compare the likely work with the cost of preparing, supervising, and reviewing it. An explicit client pairing takes priority. Use one implementation owner per overlapping file set; no automatic parallel workers or planner/worker/reviewer chain.
- Give workers compact isolated context: goal, authorized scope, acceptance checks, constraints, and relevant source locations. Do not fork the full conversation by default. Workers return changes, actual checks, and unresolved issues; they do not dispatch further agents.
- Escalate light work to the implementation worker when source inspection reveals complexity, sensitive behavior, or failed checks beyond the worker's scope. Report the evidence; avoid repeated blind attempts. Reclassify the final-review requirement if risk grows.
- The parent gathers review evidence rather than performing a second full audit before the reviewer. Supply the actual diff and identified snapshot, relevant callers, requirements, and check results. Separate staged, unstaged, and relevant untracked changes; include the agreed base for branch reviews. Let the reviewer inspect source and expand scope when evidence warrants it.
- Review once per agreed outcome, after implementation, relevant checks, obvious fixes, and any requested installation refresh. Do not treat every file, follow-up, or correction as a new task, or combine unrelated work to evade review. The implementation owner applies authorized corrections and verifies them, identifying changes since the reviewed snapshot. Another strong review for unresolved consequential uncertainty requires explaining the gap and obtaining approval; an explicit additional-review request supplies it.

## Boundaries and reporting

Routing does not authorize implementation. Apply applicable authorization rules before dispatch, including answering an active question or advice request first and waiting for explicit permission to start or resume proposed implementation when required. While that gate is pending, dispatch no mutations; pause running implementation workers at a safe boundary, collect their state, and resume only after explicit confirmation. Disclose completed or uninterruptible work without rolling it back automatically.

Before meaningful implementation, briefly explain the change, workflow effects, existing-user effects, and tradeoffs. Obtain agreement for undisclosed workflow changes or compatibility breaks. Preserve host permissions, read-only modes, and testing boundaries. A reviewer stays read-only; missing required evidence prevents a readiness claim.

Use the client reference for availability and fallback. After delegation give one compact line with confirmed roles, model IDs or aliases and observed effort when available. Distinguish a requested setting from a confirmed dispatch. Keep the review verdict last. Do not claim guaranteed savings.
