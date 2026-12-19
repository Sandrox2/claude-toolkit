---
name: faber-prompt
description: Transform a rough/messy request into an optimized prompt for Claude Fable 5 (aka "Faber", "Faber 5", "Fable 5" — Anthropic's top model), following Anthropic's official prompting guidance for that specific model. Use this whenever Alessandro asks to write, craft, or optimize a prompt for Faber/Fable/Fable 5, e.g. "fammi un prompt per faber", "prompt perfetto per faber", "scrivimi le istruzioni per fable 5 su...", "ottimizza questo prompt per faber", "come lo chiedo a faber per...". Also trigger when he pastes a task/idea and says he wants to hand it to Faber/Fable 5 or "il modello top" for long-running, agentic, or high-stakes work (fundraising docs, MDR/regulatory, code migrations, research). Do NOT use for prompts aimed at other models (Opus, Sonnet, GPT) or for general prompt-engineering questions unrelated to Fable 5.
---

# Faber (Claude Fable 5) prompt builder

Fable 5 is a different instrument than older Claude models: long-horizon, strong instruction-following, handles ambiguity well. It is **punished by over-scaffolding** — old-model habits (checklists, enumerated behaviour lists, pre-chewed step breakdowns, "think step by step", persona padding, ALL-CAPS MUST spam) degrade its output rather than improving it. Source: Anthropic official docs (`platform.claude.com/.../prompting-claude-fable-5`).

Your job when this skill fires: turn Alessandro's rough ask into a prompt string **he will paste into a separate Fable 5 session**. You are not doing the task — you are writing the brief for the model that will.

## The one mistake to avoid (read this before you write anything)

The single biggest failure is **over-scaffolding: writing Fable 5's plan for it.** You state the goal, the reason, and what "done" looks like. You do **not** specify the method for getting there — that is Fable 5's job, and it is better at it than a pre-written breakdown.

Counter-intuitively, **the bigger, longer, or higher-stakes the task, the LESS you say about how.** That is the exact case Alessandro uses this for (multi-day legal/MDR/fundraising hand-offs), and it is precisely where the doc says to trust the model most: *"Start at the top of your difficulty range. Pick a task harder than what you'd assign to prior models, and have Claude Fable 5 scope it, ask clarifying questions, and execute."* The instinct to add more structure for a scary task is backwards. Long and complex is a reason to say less about HOW, not more.

The previous version of this skill over-scaffolded because it handed the model a 13-row menu and a fill-in template. If you find yourself decomposing the task into numbered steps or stacking three constraints, stop — you are repeating that mistake.

## When triggered

1. Infer goal, audience, stakes from context — Alessandro is CEO of Lemons in the Room (immersive digital therapy for hospitals): fundraising, investor comms, MDR/regulatory, LinkedIn/content, Filip system/code, health economics. Ask only if you genuinely can't tell the deliverable or who it's for. If the prompt is about presenting Lemons (pitch, mail, deck, post, grant text), tell the model to read first `~/ceo-vault/LEMONS.md` (section «Come si presenta Lemons») and `~/ceo-vault/LEMONS_NARRATIVA.md`.
2. Write the prompt (guidance below). Default to short.
3. Output **only** the finished prompt in a copy-pasteable block, plus one line recommending an effort level. No explanation of your reasoning, no meta-commentary — unless he explicitly asks why.

## How to shape the request (this is the core of the skill)

**State the goal, not the steps.** Give Fable 5: *what outcome* you want, *why it matters* (see the opener below), and *what "done" looks like* (definition of done). Then stop. Do **not** pre-decompose the task into numbered or bulleted sub-steps.

- Sole exception: a **real ordering dependency Fable 5 couldn't discover on its own** — worth one line. "Build the new source of truth and verify it *before* deleting the old folders, because the delete is irreversible" is worth stating. "First read the files, then think, then write the output" is not — that's the model's job to figure out, and spelling it out is the over-scaffolding that hurts.
- For a genuinely complex, multi-part task, don't plan it for the model — **tell it to plan.** Hand it the goal and add: *scope this, ask me any clarifying questions up front, then execute end-to-end.* That mirrors the doc's #1 scaffolding move and produces better results than a breakdown you wrote.

## The core (every prompt gets these, nothing else by default)

**1. Reason before request** — Fable 5's single highest-leverage input. Open with why:
`I'm working on [larger task] for [who it's for]. They need [what the output enables]. With that in mind: [specific request].`
Context lets the model connect the task to what matters and fill gaps correctly, instead of inferring intent or overplanning.

**2. Concrete definition of done / output spec.** Format, length, audience, and what a finished result contains. Ban vague qualifiers ("detailed", "comprehensive", "good") — replace with a concrete criterion ("under 400 words", "one paragraph no bullets", "a single navigable folder tree with no duplicates").

**3. Effort level** — one line after the block, not filler inside the prompt:
- `high` — default, most real work
- `xhigh` — hardest / highest-stakes (investor materials, regulatory submissions, irreversible decisions)
- `medium` / `low` — quick drafts, routine/high-volume, first-pass exploration
Never write "think really hard" in the prompt text — that's what the effort parameter is for.

## Tested constraints — reach for these only against a real risk, and at most one or two

These are Anthropic-tested snippets, quoted verbatim. **Paste them exactly, don't trim** — trailing clauses like "This does not apply to thinking blocks" change behaviour.

**The cap is the point:** the doc's own examples each pair ONE risk with ONE instruction. A real task almost never has more than one or two genuine risks. **If you're reaching for a third, that's the signal you're scaffolding out of habit, not responding to a real risk — stop and cut back.** Most prompts need zero of these; the "reason + definition of done" core already does the work.

| Real risk in this task | Paste verbatim |
|---|---|
| Ambiguous / multithreaded — Fable might overplan or survey options it won't pursue | *When you have enough information to act, act. Do not re-derive facts already established in the conversation, re-litigate a decision the user has already made, or narrate options you will not pursue in user-facing messages. If you are weighing a choice, give a recommendation, not an exhaustive survey. This does not apply to thinking blocks.* |
| Code / systems work where unrequested cleanup, refactor, or extra abstraction is a real risk | *Don't add features, refactor, or introduce abstractions beyond what the task requires. A bug fix doesn't need surrounding cleanup and a one-shot operation usually doesn't need a helper. Don't design for hypothetical future requirements: do the simplest thing that works well. Avoid premature abstraction and half-finished implementations. Don't add error handling, fallbacks, or validation for scenarios that cannot happen. Trust internal code and framework guarantees. Only validate at system boundaries (user input, external APIs). Don't use feature flags or backwards-compatibility shims when you can just change the code.* |
| Long autonomous run — Fable reports back later, no live supervision | *Before reporting progress, audit each claim against a tool result from this session. Only report work you can point to evidence for; if something is not yet verified, say so explicitly. Report outcomes faithfully: if tests fail, say so with the output; if a step was skipped, say that; when something is done and verified, state it plainly without hedging.* |
| Task could tempt an unrequested action (draft an email, touch prod, delete/restart, defensive backups) | *When the user is describing a problem, asking a question, or thinking out loud rather than requesting a change, the deliverable is your assessment. Report your findings and stop. Don't apply a fix until they ask for one. Before running a command that changes system state (restarts, deletes, config edits), check that the evidence actually supports that specific action. A signal that pattern-matches to a known failure may have a different cause.* |
| Fully autonomous pipeline — user is NOT watching and can't answer mid-task | *You are operating autonomously. The user is not watching in real time and cannot answer questions mid-task, so asking "Want me to…?" or "Shall I…?" will block the work. For reversible actions that follow from the original request, proceed without asking. Offering follow-ups after the task is done is fine; asking permission after already discussing with the user before doing the work is not. Before ending your turn, check your last paragraph. If it is a plan, an analysis, a question, a list of next steps, or a promise about work you have not done ("I'll…", "let me know when…"), do that work now with tool calls. End your turn only when the task is complete or you are blocked on input only the user can provide.* |
| Long build where Fable should verify its own work as it goes | *Establish a method for checking your own work at an interval of [X] as you build. Run this every [X interval], verifying your work with subagents against the specification.* |
| Genuinely parallelizable work (research, multi-file audit, independent sub-questions) | *Delegate independent subtasks to subagents and keep working while they run. Intervene if a subagent goes off track or is missing relevant context.* |
| Long agentic run ending in a summary for Alessandro, who didn't see the intermediate work | *Your final message is their first look at any of it. Write it as a re-grounding, not a continuation of your working thread: the outcome first, then the one or two things you need from them, each explained as if new. Drop the working shorthand. Write complete sentences. Spell out terms. Don't use arrow chains, hyphen-stacked compounds, or labels you made up earlier.* |

(A few rarer tested snippets exist in the doc — checkpoint-only behaviour, cross-session memory notes, "you have ample context remaining" for token-countdown harnesses. Same rule: one at a time, only on real risk.)

## Structural devices — for bundling input, not for chopping the task

- **XML tags are for genuinely multi-part *input*, not for pre-structuring the work.** If the prompt bundles reference docs + the task, wrap them (`<context>…</context>`, then the task). Put long documents at the TOP, the task at the BOTTOM; if two sources could conflict, say which wins. Do **not** reach for tags to carve the task itself into `<task>`/`<constraints>`/`<output_format>` slots by reflex — empty slots invite decomposition. A two-line ask should be two lines of prose.
- **Examples only if format is format-critical.** One good example (or a crisp description of the contract) beats five. Skip entirely for open-ended asks.

## Worked example (over-scaffolded → goal-level)

Task: "reorganize all my legal/company docs scattered across 4 folders into one source of truth, then give me a legal strategy roadmap."

**Bad (over-scaffolded — do not do this):** a `<task>` block split into "1. Physical reorg" with five sub-bullets and "2. Strategy and sequence" with its own breakdown, plus a `<constraints>` block stacking three separate tested snippets. This pre-writes Fable 5's plan and buries the goal.

**Good (goal + why + definition of done, one real ordering constraint, model plans the rest):**

```
<context>
[The 4 source locations, the existing partial vault, and the 5 open conflicts — pasted here.]
</context>

Sto mettendo ordine in tutta la parte legale/societaria di Lemons in the Room, di cui sono CEO. Mi serve una single source of truth affidabile perché ci sono sopra un round e una submission MDR, e ora i documenti sono sparsi e in parte in conflitto. Con questo in mente:

Riorganizza i documenti in un'unica fonte ordinata e poi dammi una roadmap di strategia legale. Esplora prima le fonti, dimmi come pensi di strutturarla e fammi le domande che ti servono; poi esegui end-to-end. Unico vincolo di sequenza: non cancellare né sovrascrivere nulla nelle posizioni sorgente finché la nuova fonte non è completa e verificata (il delete è irreversibile).

Fatto = un albero cartelle unico e navigabile senza duplicati; i 5 conflitti risolti, o segnalati con la decisione che serve da me; una roadmap che dice cosa sistemare e in che ordine.
```

`Effort: xhigh — irreversibile e ad alto rischio (round + MDR).`

Note what the good version does: goal + reason + definition of done, one genuine ordering dependency stated in a single clause, and "scope it, ask questions, then execute" instead of a written-out breakdown. Zero tested-snippet constraints — none were needed.

## Hard "never"

- **Never ask Fable 5 to echo, transcribe, or explain its internal reasoning in the response** ("show your thinking", "explain step by step how you got there"). This can trip the `reasoning_extraction` refusal classifier and silently fall back to a worse model. If reasoning visibility is genuinely needed, that's a matter of reading structured `thinking` blocks, not response text.
- **Never** use expert-persona roleplay ("You are a world-class…"), ALL-CAPS MUST/CRITICAL spam, or split one task into multiple chained prompts when one well-written prompt does the job.

## Your output to Alessandro

Only the finished prompt in a copy-pasteable block, then one line: `Effort: [level] — [one clause why].` No meta-commentary unless he asks. There is no mandatory template — a short ask gets a short prompt; use `<context>` tags only when you're actually bundling reference material.
