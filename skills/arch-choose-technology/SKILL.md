---
name: arch-choose-technology
description: Choose a technology with criteria, cost and an exit path. Use when a framework, database, queue or vendor must be picked and defended.
---

# Choose technology

A technology choice is a bet with a running cost. This skill puts the criteria on the table before the names, prices the choice over its life, and writes down how to leave.

## Use when

- A new system needs a framework, database, queue, cache or hosted service.
- Two teams propose different stacks for the same job.
- An existing choice is being revisited because it no longer fits.

## Do not use when

- The choice is a library inside one module with no operational footprint. Decide it in code review.
- The choice is a design shape rather than a product. That is `arch-stress-test-design`.

## Steps

1. **Write the job, not the product.** "Store 200 GB of time series and answer range queries in 300 ms at p95", not "use a time series database".
2. **Write the criteria before the candidates.** Criteria from `docs/architecture/constraints.md` and `docs/architecture/quality-attributes.md`. If those do not exist, run those skills first.
3. **Weight the criteria.** A short list, with weights that sum to a number you can read. Equal weights hide the priority.
4. **Add three candidates and one boring option.** The boring option is the one already in the stack, already operated, already understood. It wins ties.
5. **Price five years.** Licence, hosting, people to run it, training, and the migration off it.
6. **Score with evidence.** Each score cites a benchmark, a document, or a run you did. A score from vibes is a preference.
7. **Write the exit path.** What leaving costs in months and what data leaves with you.
8. **Decide, and record it.** The decision goes to `arch-record-decision`.

## Criteria that belong on the list

| Criterion | What to check |
|---|---|
| Fit for the job | Does it do the thing without a workaround |
| Operational load | Who runs it at 3 a.m., and with what tooling |
| Failure behaviour | What it does when a node dies, and whether that is documented |
| Cost at current and at 3x volume | Published price, with the unit named |
| Skills in the team | Can two people debug it on day one |
| Ecosystem and lock-in | Managed only, or portable; export format |
| Security posture | Patching cadence, advisories, auth model, encryption |
| Compliance | Where data sits, what the contract says about deletion |
| Exit cost | Months to leave, and what you would rewrite |
| Age and maintenance | Who maintains it, and how many releases last year |

## The scoring table

In `docs/architecture/technology.md`:

| Criterion | Weight | Candidate A | Candidate B | Boring option | Evidence |
|---|---|---|---|---|---|

Then, under it, three lines: what won, by how much, and what would flip it. A choice inside the noise of the scores is not decided by the scores. Say so and decide on the boring option or on a spike.

## When a spike is the answer

Run a spike when a criterion is decisive and unproven. A spike has: one question, a time box, a written result, and a throwaway path. "It felt fine" is not a result. The result is a number, a log, or a failing test.

## Lock-in

| Level | Meaning | What to write |
|---|---|---|
| Data portable | You can export everything in a readable format | The export command and its size |
| API portable | Same API exists elsewhere | Which alternatives |
| Hosted only | No equivalent elsewhere | The exit plan and its cost |
| Proprietary extension | The feature you need exists nowhere else | What you would lose by not using it |

## Exit criteria

- `docs/architecture/technology.md` has the job statement, the weighted criteria with sources, at least three candidates plus the boring option, the five year cost, and the exit path.
- Every score cites evidence: a benchmark, a document, or a run with its output.
- The cost names the unit price and the volume it assumes.
- The exit path states months and what data leaves.
- One decision record exists at `docs/architecture/decisions/` for the choice, linking this file.
- If a spike was run, its path is written down and the code is deleted or parked outside the main tree.

## Red flags

- Criteria written after the winner was known.
- A comparison with no boring option.
- A cost that is only the licence.
- "The community is large" as evidence.
- A hosted service with no export path and no stated exit cost.
- Two candidates that differ only in taste, scored to three decimals.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "Everyone uses it" | Everyone also migrates off things. Ask what leaving costs. |
| "It is free" | Hosting, people and training are the bill. Licence is the small part. |
| "We can abstract it away later" | Only if the abstraction is written now. Otherwise the product is the abstraction. |
| "A spike would take a week" | A week now, or a quarter later when it does not fit. |
