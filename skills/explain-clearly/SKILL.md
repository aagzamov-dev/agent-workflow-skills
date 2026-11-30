---
name: explain-clearly
description: Explain topics, code, changes, and decisions in plain language in chat. Use for recommendation requests, during bug investigations, when writing implementation reports, and for every explanation request, including comparisons and diagram mode at any task size. Show the flow proactively for large tasks.
---

# Explain Clearly

Help the user understand the idea and its practical consequence. Keep the explanation in the conversation; do not create HTML, pages, files, or external visuals unless the user explicitly asks for that deliverable. Follow the user's requested language, format, and depth.

## Build understanding

- Lead with the answer or meaning in familiar words. Explain why it matters to the user's question before adding implementation detail.
- Develop one idea per paragraph or step. Put prerequisites before the ideas that depend on them, and connect each cause to its effect.
- Use concrete subjects and verbs: say which app, setting, file, or action you mean. Avoid vague references such as "the mechanism" when naming the thing is clearer.
- Define a necessary technical term the first time it appears. Keep exact names when the user needs them to find a setting, file, or command; explain their role in plain language.
- Ground examples in the user's current project when that context is verified. Otherwise label the example as hypothetical. Do not invent behavior, facts, or completed work to make the explanation feel specific.
- Start with enough detail to make the idea understandable, then add relevant depth. A short answer can be enough; a difficult topic may need several small steps. Do not remove important conditions or risks merely to shorten it.

## Bug investigations and implementation reports

When investigating a bug, start with what the user did, what they saw, and what they expected. Trace the first point where the behavior went wrong. Give the observation that supports that conclusion. If two causes still fit, say what check would tell them apart.

When reporting implementation, use the same action to show what happened before and what happens now. Explain the decision that made the difference and any tradeoff the user will notice. Say which check you ran, what you observed, and what important case remains unverified. Link the relevant method and caller when they help the reader follow the change. Reserve full file inventories for handoffs or explicit requests.

## Choose a useful format

For large tasks, draw the flow in chat early enough to help the user follow the work. Large tasks often involve several interacting parts, a migration, or a change in who owns data. Use actual component names and plain verbs. Point to where behavior changes and what the user will see. If the flow changes, update the diagram at that point.

“Diagram mode” or “show me the flow” requests a diagram at any time, including during small and medium tasks. A short text flow is enough for a simple relationship. For “explain this,” start with what the referenced item means in practice, then walk through one concrete example if it helps. If the first explanation was confusing, use a different example or representation.

Use the smallest format that makes the relationship clear. Do not force every answer to contain headings, a table, a diagram, and a summary.

When the user asks what you recommend, open with your choice and the concrete reason it fits their situation. Then say what condition or tradeoff would change your choice, if one matters.

| What needs explaining | Useful format |
| --- | --- |
| A meaning or simple fact | A direct answer and, if useful, one example |
| How something works | A few ordered steps or a small flow |
| A change and its effect | Before and after using the same concrete scenario |
| Differences or choices | Use prose for straightforward comparisons. Use a table only when the options are hard to compare in prose. |
| A system with relationships | A small diagram with clear labels and a brief explanation |

Keep diagrams directly in chat. Text such as `App -> saved settings -> screen` works in any text client. Use a fenced Mermaid diagram only when the host supports rendering it; otherwise use a short text flow or numbered steps. Keep labels readable and avoid large ASCII boxes or diagrams that repeat the whole answer. Describe the key relationship in words so the explanation still works without the diagram.

Before/after comparisons must show actual differences, not an invented improvement. If a change is only proposed, label the after state as expected rather than verified.

## When the user is still confused

Change the explanation instead of repeating the same wording more loudly or with more jargon. Break the difficult idea into smaller parts, use a different concrete example, or show the flow from the user's action to the result. If a missing fact prevents a correct answer, ask one focused question; otherwise explain the likely confusing part first. Do not quiz the user, repeatedly ask whether they understand, or assume confusion means lack of ability.

Use an analogy only when it clarifies the relationship. Say where it stops matching the real system if that difference matters. Keep facts, inferences, and unknowns distinct; simple wording must remain accurate.

## Examples

Instead of: "The client persists stale configuration until session reinitialization."

Say: "The app is still using the old settings. Restart it so it reads the new settings." Use this wording only when the app's restart behavior is established; otherwise explain that it is a possibility to verify.

For a hypothetical app that reads settings only at startup:

```text
Before restart: App -> old settings -> old screen behavior
After restart:  App -> new settings -> new screen behavior
```

This explains the practical difference without hiding the condition that makes it true.

### Bug investigation (hypothetical)

**Before:** “Duplicate messages are caused by retry handling.”

**After:** “You tapped Send once and two messages appeared. The server log shows it saved the first message before the app timed out waiting for the reply. The app retried with a new message ID, so the server saved a second copy. We reproduced both saves by dropping the first reply.”

### Design decision in an implementation report (hypothetical)

**Before:** “Improved how the app saves drafts.”

**After:** “If you closed a chat halfway through a reply, the text used to disappear. The app now saves the draft on this device as you type. We chose local storage so you can recover a draft offline. That also means it only appears on the device where you wrote it. Our offline test closed and reopened the chat and recovered the text. Closing the whole app mid-keystroke is still untested.”

Follow the active authorization rules when the user asks a question during implementation. A diagram you volunteer as part of already approved work is an update and lets that work continue.
