---
name: arch-model-domain
description: Name domain boundaries and invariants before any schema. Use when naming the parts of a system, splitting a monolith, or deciding what one service owns.
---

# Model the domain

Names the concepts, the invariants that must always hold, and the boundaries where a term changes meaning. Everything downstream (modules, contracts, schemas) takes its shape from here.

## Use when

- The system is being split, merged, or named for the first time.
- Two teams use the same word for different things, or two words for the same thing.
- An invariant keeps being enforced in two places and drifting.

## Do not use when

- The domain is modeled and unchanged. Go to `arch-design-module-boundaries`.
- The work is a field addition inside an existing entity.

## Steps

1. **List the terms the business uses.** From interviews, tickets, support threads, the database column names, and the words people say out loud. Not from the code's class names.
2. **Give each term one definition.** One sentence, in the business's language. A term with two definitions is either two terms or a boundary.
3. **Find the invariants.** What must be true at every moment, no matter which code path runs. "An order never has a total below zero." "A reservation never overlaps another for the same seat."
4. **Group terms that change together.** A boundary goes where the rate of change, the owner, or the language changes. Not where the framework has folders.
5. **Draw the context map.** Which group talks to which, and what passes between them.
6. **Name the owner of each invariant.** Exactly one boundary enforces it. If two enforce it, they will disagree.

## The boundary test

A proposed boundary is real when all four hold:

| Test | Question | Fails when |
|---|---|---|
| Owns state | Is there data only this boundary may write? | Two boundaries write the same row |
| Owns a term | Does the word mean one thing inside? | The definition depends on the caller |
| Changes alone | Can it ship without the other side shipping? | Every change needs a lockstep deploy |
| Fails alone | If it is down, does the rest still do its job? | Everything returns 500 |

A boundary that fails two or more is a folder, not a boundary.

## Context map

| Upstream | Downstream | What passes | Shape (conformist, published language, anti-corruption layer, shared kernel) | Who may break whom |
|---|---|---|---|---|

- **Conformist:** downstream takes upstream's model as is. Cheap, and it couples them.
- **Published language:** a versioned contract both sides read. Costs a schema and a review.
- **Anti-corruption layer:** downstream translates. Costs code, buys independence.
- **Shared kernel:** both own a piece. Costs coordination on every change.

Name the shape. A map with no shapes hides the coupling that will bite.

## Invariants table

| Invariant | Enforced at | Checked by | What happens on violation |
|---|---|---|---|

"Checked by" is a test, a constraint, or a transaction boundary. An invariant with no check is a comment.

## Exit criteria

- `docs/architecture/domain.md` has: term list with one definition each, boundary list with the four tests answered, context map with shapes, invariants table.
- Every invariant has exactly one enforcing boundary and one check.
- Every boundary passes at least three of the four tests, or is written down as a folder with the reason.
- Every context map row names a shape.
- Each boundary name appears in `docs/architecture/building-blocks.md` after that skill runs, spelled identically.
- No table has an empty cell in the shape or check column.

## Red flags

- Boundaries named after the framework, the team's org chart, or the database schema.
- A term defined by what the code does instead of what the business means.
- An invariant enforced in two services.
- A context map with arrows and no shapes.
- "It is all one domain for now" with no date or trigger to split.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "The domain is simple, one service is fine" | Then the boundary work is one page. It still names the invariants. |
| "We will split it when it hurts" | The split is cheap only if the term definitions exist before the hurt. |
| "The database schema is the model" | A schema is one implementation of the model and usually a lossy one. |
| "Two teams can both enforce that rule" | They will disagree within a quarter. Pick one owner. |
