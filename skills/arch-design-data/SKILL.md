---
name: arch-design-data
description: Decide the schema, storage and migration with a rollback. Use when data shape, consistency or a schema change is at stake.
---

# Design data

Data outlives code. This skill fixes the shape, the owner, the consistency rule and the path back if the change goes wrong.

## Use when

- A new entity or field is needed, or a table is being split or merged.
- Two systems write the same data and disagree.
- A migration must run on live data.

## Do not use when

- The change is a query optimisation with no schema change.
- The question is which database product to buy. That is `arch-choose-technology`.

## Steps

1. **Name the owner.** One module writes this data. Everyone else reads through it or gets a copy with a stated lag. Two writers is the defect this skill exists to prevent.
2. **Write the shape.** Fields, types, nullability, defaults, bounds. Say what null means for each nullable field.
3. **Write the invariants.** What the database enforces, and what only code enforces. A database constraint that can express the rule is cheaper than a code path.
4. **Pick the consistency level.** Read your writes, eventual with a stated lag, or transactional across these tables. Name the user-visible consequence.
5. **Design the migration in expand and contract.** Add, backfill, switch reads, stop writing the old shape, drop. Each step ships alone and is safe to stop after.
6. **Write the rollback.** The exact command or the exact forward fix, and which one applies at each step.
7. **Say how it is verified.** Row counts, a checksum, a sample query that must return zero rows.

## Consistency choices

| Choice | User sees | Costs | Fits |
|---|---|---|---|
| Strong, same transaction | The write is visible immediately | Locks, latency, one node | Money, inventory, identity |
| Read your writes | Own change visible, others lag | Sticky routing or a token | Profile edits, settings |
| Eventual with stated lag | A stale value for a stated time | A lag metric and a UI that tolerates it | Feeds, counters, search |
| Eventual, unbounded | Whatever arrives | Confusing bugs | Nothing user facing |

Unbounded is a decision too. If the lag has no bound, write that down and name the reconciliation job.

## Migration table

| Step | Ships alone | What it does | Verified by | Rollback |
|---|---|---|---|---|
| 1 expand | yes | Add the new column or table, nullable | column exists, writes still work | drop it |
| 2 dual write | yes | Write both shapes | mismatch count is zero | stop writing new |
| 3 backfill | yes | Fill history in batches | zero rows left to fill | none needed, idempotent |
| 4 switch read | yes | Read the new shape | error rate and a sample comparison | flip the flag back |
| 5 stop old write | yes | Remove the old path | no writer for a full cycle | restore the path |
| 6 contract | yes | Drop the old column | schema matches, nothing reads it | restore from backup |

Rules that keep this safe:

- No step both changes a shape and changes behaviour. One at a time.
- Every backfill is idempotent and resumable, with a progress query.
- Nothing is dropped until no code path reads it for a full deploy cycle.
- A destructive step gets its own change, so a revert does not need a partial revert.

## Fields that need a rule

| Field kind | Rule to write |
|---|---|
| Money | Integer minor units or decimal, never float. Currency beside it. |
| Time | Store UTC with a zone offset or a zone id. Never a local time without one. |
| Identity | The id format and who generates it. Never reuse a deleted id. |
| Personal data | Which fields, retention period, who may read, how it is deleted |
| Soft delete | What a deleted row means, and which queries must filter it |
| Status | The full set of values and the allowed transitions |

## Exit criteria

- `docs/architecture/data.md` has: owner per entity, shape, invariants with where they are enforced, consistency choice with the user-visible consequence, migration table, rollback per step.
- Every nullable field has a stated meaning for null.
- Every money, time, identity and personal data field has a rule.
- The migration table has a verification and a rollback per row.
- A verification query exists for the backfill step and returns zero before the switch.
- The rollback was executed or rehearsed on a copy, and the output is attached to the review.

## Red flags

- Two services writing the same table.
- A migration with no backfill verification.
- A drop in the same change as the code that stops using it.
- A float for money.
- A nullable column whose null means three different things.
- "We will fix the data by hand if it goes wrong."

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "It is a small migration, it will run in a second" | A second on a lock is an outage on a busy table. Expand and contract still applies. |
| "We can always restore the backup" | A restore loses everything after the backup. That is not a rollback for a live system. |
| "Eventual consistency is fine here" | Then state the lag and the reconciliation. Unstated is where the bugs live. |
| "The ORM handles the schema" | The ORM handles the tool. The rules and the rollback are still yours. |
