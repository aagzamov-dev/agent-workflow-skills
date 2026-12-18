# Claude Code routing

Use only Claude Code roles and native aliases. Never query another provider, run its resolver or reuse its cached choices. Keep the selected main model.

- Opus parent: assign nontrivial code to one Sonnet worker, including simple bounded code at low effort. Stay responsible for decisions and integration.
- Sonnet parent: implement ordinary changes directly. Use Opus for required independent review or a genuinely unresolved consequential plan. Do not send routine code to a stronger model just to alternate.
- Other or unknown parent: work directly unless a useful bounded handoff or required review applies.

| Profile | Native alias | Purpose |
| --- | --- | --- |
| workflow-light-worker | haiku | Isolated low-complexity work |
| workflow-worker | sonnet | Implementation |
| workflow-planner | opus | Exceptional planning |
| workflow-reviewer | opus | Independent review |

Reuse aliases in session and let the client resolve them. No inventory call or shared disk cache is needed. Aliases track provider recommendations and may be pinned by settings. On an account, provider or configuration change, an explicit latest request or an unavailable model, discard any remembered resolution and check the client's available choices once. Do not promise an exact version without evidence. Respect overrides and use only an authorized same-provider equivalent.

For a non-fork worker pass the task's effort at invocation when supported. Otherwise use the installed profile default. Leave unsupported levels unset, including on lightweight models. Keep planning and review read-only. If profiles are disabled, carry the same roles and constraints into supported native delegation.

See [model aliases](https://code.claude.com/docs/en/model-config) and [subagent effort](https://code.claude.com/docs/en/sub-agents).
