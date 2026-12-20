---
name: arch-interview-constraints
description: Extract the hard limits and the real goal before designing. Use when the request is a wish, when scope is open, or when nobody has said what cannot change.
---

# Interview the constraints

A design is only as good as the limits it respects. This skill gets the limits on the table, in writing, before anyone draws a box.

## Use when

- The request names a wish ("make it scale", "clean up the architecture") with no limit attached.
- Nobody can say what must not change: budget, deadline, headcount, existing contract, regulator, vendor.
- Two stakeholders describe different systems in the same conversation.

## Do not use when

- The constraints are already written and dated. Read them and go to the next skill.
- The work is a bug fix inside an existing boundary.

## Ask one question at a time

Batch questions get answered selectively. Ask one, write the answer down, ask the next. Stop asking when the answer no longer changes the design.

Order of questioning:

1. **What breaks if this does not exist?** The goal, in the user's words. Not the feature.
2. **What cannot change?** Contract with an outside party, schema with data you cannot migrate, a signed vendor, a regulator, a deadline that is already promised.
3. **What is the budget?** Money per month, people, and time. A number, or "unknown" written down as unknown.
4. **Who decides?** The person who can say no. A design approved by nobody is a draft.
5. **What has already been tried?** Prior attempts and why they stopped. This is where most rework hides.
6. **What would make this a failure even if it ships?** The unacceptable outcome. Security, data loss, a support load nobody can carry.

## Separate the four kinds of statement

Every answer goes in exactly one column. Mixing them is how a preference becomes a mandate.

| Kind | Test | Where it goes |
|---|---|---|
| Constraint | Cannot be changed by this team, this year | Constraints table, with the source |
| Requirement | Must be true for the design to be accepted | Quality scenarios |
| Preference | Someone would like it | Open questions, marked as preference |
| Assumption | We believe it, nobody confirmed it | Assumptions, with what would falsify it |

An assumption that would change the design if false is a question, not an assumption. Ask it.

## Write `docs/architecture/constraints.md`

```markdown
# Constraints

## Goal
One paragraph, the user's words, no solution in it.

## Constraints
| Constraint | Kind (technical, organizational, legal, budget) | Source | What it forbids |
|---|---|---|---|

## Assumptions
| Assumption | If false, what changes | How to confirm |
|---|---|---|

## Open questions
| Question | Who can answer | Blocks which unit |
|---|---|---|

## Deciders
| Name or role | What they can approve or refuse |
|---|---|
```

"Source" is a person, a document, or a contract. A constraint with no source is an assumption, and it moves to that table.

## Rules

- A constraint that forbids nothing is not a constraint. Write the thing it rules out.
- Numbers or unknown. "Fast", "cheap" and "soon" do not survive into the document.
- Never invent a constraint to make a design easier. If it is your preference, it goes in the preference column.
- An unanswered question that blocks a unit is reported as a blocker, not filled with a guess.
- Deadline constraints get a date and the consequence of missing it.

## Exit criteria

- `docs/architecture/constraints.md` exists with the five sections above.
- Every constraint row has a source and a "forbids" cell.
- Every assumption has a falsifier and a way to confirm it.
- No open question is left without the unit it blocks.
- `grep -c "unknown" docs/architecture/constraints.md` reflects real unknowns rather than placeholders, and each one is either accepted in writing or listed as an open question.

## Red flags

- A goal paragraph that names the solution.
- Constraints with no source.
- "Performance must be good" in the constraints table.
- An assumption that quietly decided the whole design.
- A decider list that is empty.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "The requirements are obvious from the ticket" | The ticket says the feature. The limits are what the design is judged on. |
| "Asking too many questions looks slow" | One question at a time, six at most, is cheaper than a redraw. |
| "I will note assumptions at the end" | An assumption written at the end has already shaped the design. Write it first and check it. |
| "The budget is not my problem" | Then it is an unknown with a consequence, written down. |
