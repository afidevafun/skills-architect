---
name: arch-assess-blast-radius
description: Find what a change would break before you commit to it. Use when a design touches shared state, a contract, or a dependency others rely on.
---

# Assess blast radius

Answers one question before a design is committed: if this is wrong, how far does it reach. The output is a list of what it touches, the single fact that makes it safe, and the cheapest way to find out that the fact is false.

## Use when

- The change touches a shared table, a published contract, or a dependency direction.
- The design moves data between systems or changes who owns state.
- Someone says "this should be safe" and nobody can say why.

## Do not use when

- The change is confined to one module with no external caller.
- The question is whether the design is good. That is `arch-stress-test-design`.

## Steps

1. **Trace every system the change touches.** Not just the code you edit. The callers, the consumers of the data, the jobs that read the table, the dashboards, the exports, the clients on old versions.
2. **Find the one fact the change is safe because of.** One sentence. "Nothing outside this service reads that column." "Every caller sends the id." If you cannot write it, the change is not safe yet, it is hopeful.
3. **Rate how you know that fact.** The ladder below. Below level 3, the design has an unproven assumption at its base.
4. **List the risks with a location.** File and line, or a named system and query. A risk with no location cannot be checked.
5. **Name what is cleared, with how.** Each cleared item cites the check that cleared it.
6. **Write the cheapest reproduction of the failure.** The smallest command, query or test that would show the fact is false. Run it before the change merges.

## The certainty ladder

| Level | Evidence | Trust it for |
|---|---|---|
| 1 | Someone said so | Nothing. This is a lead. |
| 2 | A file and line that shows it | A code path, not a runtime truth |
| 3 | You walked the failure path and found no other caller | A merge, with a written trace |
| 4 | You ran it and saw the behaviour | A merge |
| 5 | You reproduced it in the running system | A migration or a breaking change |

A breaking change to a shared contract needs level 4 or 5. A new internal module needs level 3.

## The blast radius table

In `docs/architecture/reviews/<date>-<topic>-blast-radius.md`:

| Touched system | How it touches | What breaks if this is wrong | Evidence level | Cleared by |
|---|---|---|---|---|

Then:

```markdown
## The one fact
<the sentence the change depends on>

## Evidence
<level, and the command or trace that supports it>

## Risks
- <risk> at <file:line or system and query>

## Cheapest reproduction
<command, and its output>
```

## Blast radius by kind of change

| Change | What to trace |
|---|---|
| Column added or dropped | Readers, writers, exports, reports, backups, downstream syncs |
| Contract field changed | Every consumer, including clients on old versions and mobile apps in the store |
| Dependency direction changed | Every import that now crosses the new line, and the build order |
| Service split | Every in-process call that becomes a network call, with its latency and failure mode |
| Auth model change | Every role, every job, every script with a token |
| Queue added | Who consumes, what happens on redelivery, what happens when the queue fills |

## Exit criteria

- The blast radius file exists with the table, the one fact, the evidence level, the risks with locations, and the cheapest reproduction.
- Every touched system has a row, including jobs, exports and clients.
- The evidence level is at least 3, or the file says what would raise it and the change is held.
- The reproduction was run, and its output is in the file.
- Every cleared row names the check that cleared it.
- Any row that cannot be cleared is reported as a blocker, not a note.

## Red flags

- "It should be safe" with no fact behind it.
- A trace that only covers the repository you are in.
- A risk with no location.
- A reproduction that was written but never run.
- A consumer list copied from a diagram.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "grep found nothing, so nothing reads it" | grep finds the code you can see. Jobs, exports and dashboards live elsewhere. |
| "We control every caller" | Prove it with a level 3 trace. Otherwise it is a belief. |
| "The type checker will catch it" | Types do not cross the network, the table or the queue. |
| "It is only a rename" | A rename is the classic breaking change. The name is the contract. |
