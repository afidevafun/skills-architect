---
name: arch-record-decision
description: Record a decision with its alternatives and consequences. Use when a choice is expensive to reverse, contested, or will be asked about later.
---

# Record the decision

A decision that lives only in a chat will be re-litigated. This skill writes it down so the next person knows what was chosen, what was rejected, and what it now costs.

## Use when

- The choice would be expensive to reverse: a contract, a schema, a dependency direction, a technology, a boundary.
- Two reasonable people disagreed, and the argument will come back.
- A rule now constrains future work and nobody knows why.

## Do not use when

- The choice is reversible in an afternoon with no data migration. Write it in the pull request.
- The decision has not been made yet. Run the skill that makes it, then record it.

## The shape

One file per decision: `docs/architecture/decisions/ADR-<n>-<slug>.md`. Numbered in order, never reused, never renumbered.

```markdown
# <n>. <decision in the imperative>

- Status: proposed | accepted | rejected | superseded by ADR-<n> | deprecated
- Date: YYYY-MM-DD
- Deciders: <who could say no>
- Related: <links to artifacts and other decisions>

## Context

The forces at play: constraints, quality scenarios, the state of the system, the deadline.
Facts, with sources. No solution in this section.

## Options

| Option | What it means | Cost | Risk | Reversible |
|---|---|---|---|---|

## Decision

What we will do, in the present tense. One paragraph, no hedging.

## Consequences

- What becomes easier.
- What becomes harder.
- What is now forbidden.
- What must be checked, and where the check lives.

## Rejected options

Each one with the reason it lost, in one line. Not "it was worse".
```

## Rules

- **Context has no solution in it.** If the decision appears before the decision section, the record is a justification, not a record.
- **Every rejected option gets a reason.** A record with one option is a note, not a decision.
- **Consequences include the cost.** A decision with only benefits is unfinished.
- **Supersede, never edit.** A changed decision gets a new record; the old one gets `superseded by ADR-<n>`. Editing history is how a decision becomes a rumour.
- **Link the artifact.** The decision names the file it changed.
- **Status is one of the five.** No "done", no "final-ish".
- **Date is the decision date**, not the writing date, when they differ. Say which if it matters.

## What makes a decision worth recording

| Test | Record it |
|---|---|
| Would a new engineer ask why | Yes |
| Does it forbid something someone will want | Yes |
| Did two teams disagree | Yes |
| Will it be expensive to undo | Yes |
| Is it a preference between equals | No, note it in the artifact |

## The index

`docs/architecture/architecture.md` lists every decision with number, title, status and date. A superseded decision stays in the list with its status, because the old question comes back.

## Exit criteria

- `docs/architecture/decisions/ADR-<n>-<slug>.md` exists with every section above filled.
- At least two options in the options table, each with a reason for losing in the rejected section.
- Consequences list at least one thing that becomes harder and one check with a location.
- The status is one of the five values, and a superseded record points at its replacement.
- The decision appears in the index in `docs/architecture/architecture.md`.
- `ls docs/architecture/decisions/ | sort | tail -1` is the highest number, and it matches the number in the file's title.
- Every other artifact the decision changed links back to it.

## Red flags

- A record written after the code shipped, with the options reconstructed from memory.
- One option and a paragraph of justification.
- Consequences that list only benefits.
- Status "done".
- A decision edited in place after a reversal.
- Two records with the same number.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "The code is the documentation" | The code shows what, never what was rejected. The rejected option is the expensive part. |
| "We will write it when the design is final" | The decision is the moment of change. Writing later loses the forces. |
| "It is obvious why we chose this" | Obvious to the author, invisible in a year, contested by whoever inherits it. |
| "Nobody reads these" | They read them exactly once, at the worst moment, and then the cost is paid or avoided. |
