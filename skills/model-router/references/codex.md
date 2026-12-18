# Codex routing

Use only Codex models from the active host. Keep the selected parent.

- Astra parent: assign nontrivial code to one Sol worker. Use low effort for simple bounded changes, medium for ordinary work. The parent makes decisions and integrates.
- Sol parent: implement ordinary work directly. Use Astra for required independent review or an unresolved consequential plan. Do not spend an extra call on ordinary work just to alternate.
- Other or unknown parent: work directly unless a useful bounded handoff or required review applies.

| Profile | Family | Purpose |
| --- | --- | --- |
| workflow-light-worker | Terra | Simple isolated work |
| workflow-worker | Sol | Implementation |
| workflow-planner | Astra | Exceptional planning |
| workflow-reviewer | Astra | Independent review |

## Resolve only before delegation

1. Respect exact pins. Otherwise reuse a fresh selection in this session for up to 24 hours from discovery. Never extend the deadline on a hit. Discard it on client, provider, account or workspace identity changes. If identity or time is uncertain, skip persistent reuse. Never read credentials to identify an account.
2. For cross-chat reuse when a stable nonsecret account and provider scope is exposed, run `python3 ~/.agents/skills/model-router/scripts/models.py --scope SCOPE` with that quoted scope (include client and workspace). On a hit use the returned family IDs immediately. For disk hits with unknown discovery time, recheck the local helper on the next handoff instead of starting a new session TTL. Exit 1 means miss. Skip disk access if unavailable or prohibited.
3. On a miss, explicit latest request or unavailable model, bypass stale choices. Use the host's agent model inventory once, never a probe agent. Invalidate stale disk entries with the same command plus `--invalidate` before forced refresh. Pass the complete list of supported stable IDs as separate arguments after `--models` to the scoped command. Reuse its JSON result. Without persistence choose the highest numeric version per family from the inventory in memory. Do not invent aliases. If a family is absent, use the shared fallback rules. Do not loop on a rejection or retry a worker that already started.
4. Prefer explicit runtime model and effort selection. When installed profiles fix either value, use an isolated generic agent with the resolved settings and the matching profile's instructions and permissions if supported. Never bypass a host restriction. Preserve read-only reviewer/planner boundaries. Without runtime selection use the installed profile only when compatible and disclose that its version and effort are fixed. If discovery is unsupported, never claim a fallback is the latest.

See [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents).
