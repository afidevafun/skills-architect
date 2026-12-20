---
name: arch-design-interfaces
description: Write the contract between two parts and how it changes. Use when a module, service or client must call another and the shape must outlive both.
---

# Design interfaces

A contract that two sides build against. This skill writes it, defines what counts as breaking it, and says how it changes without a lockstep deploy.

## Use when

- Two services, a client and a server, or a public API must agree on a shape.
- A contract is about to change and nobody knows who is calling.
- A contract is duplicated in three places with three different error formats.

## Do not use when

- The boundary is inside one process with no external caller. That is `arch-design-module-boundaries`.
- The question is what is stored. That is `arch-design-data`.

## Steps

1. **Name the caller and the callee, and who else calls it.** A contract with an unknown consumer list cannot be changed safely.
2. **Write the operations, not the endpoints.** One line per operation: intent, input, output, failure.
3. **Write the failure set before the success shape.** Every operation names its failures and what the caller should do with each.
4. **Decide the versioning rule.** How a change ships, and what makes it breaking.
5. **Write one example request and one example response per operation.** Examples catch what prose hides.
6. **Put the contract in a check.** A schema diff in CI, or a contract test both sides run.

## What every operation declares

| Field | Content | Bad |
|---|---|---|
| Intent | What it does, in the caller's words | "Handles the request" |
| Input | Types, required or optional, bounds | `object` |
| Output | Types and what each field means | `data` |
| Failures | Each one, with a code and the caller's move | "500 on error" |
| Idempotency | Safe to retry, or not, and the key | Not stated |
| Timeout and retry | Expected latency, retry budget, backoff | Infinite retry |
| Volume | Requests per second at peak, and payload size | Unstated |

An operation without an idempotency answer will be retried anyway. Say whether a retry is safe.

## Breaking change test

A change is breaking when a caller that was correct stops working. Nothing else counts.

| Change | Breaking | Why |
|---|---|---|
| Add an optional request field | No | Old callers do not send it |
| Add a field to the response | No, if callers ignore unknown fields | Fails for strict parsers |
| Remove or rename a response field | Yes | Callers read it |
| Make an optional field required | Yes | Old callers omit it |
| Narrow a type or tighten a bound | Yes | Values that were valid are rejected |
| Add a new failure code | Yes, for callers that switch exhaustively | Unhandled branch |
| Change the meaning of a value | Yes | Silent wrong behaviour |
| Change ordering or default page size | Yes | Callers depend on both |

Write the rule in the contract: consumers ignore unknown fields, producers never reuse a name with a new meaning.

## Error shape

Pick one shape for every operation in the system and keep it. It carries: a stable machine code, a human message, the request id, and the fields that were wrong.

- The machine code is part of the contract. The human message is not, and may change.
- Never put a stack trace or a database error in the message.
- The request id must appear in the response and in the logs, so a report can be traced.

## Versioning

| Strategy | When it fits | Cost |
|---|---|---|
| Additive only, no version number | Internal callers you control | Needs a strict compatibility rule and a check |
| URL or media type version | Public API with unknown consumers | Two versions to run and support |
| Consumer-driven contract test | Two teams, one repo each | Both sides run the test in CI |

Name the deprecation path: how long the old shape runs, who is notified, and what signals that nobody calls it. See `arch-record-decision` for the choice itself.

## Exit criteria

- `docs/architecture/contracts.md` has one section per operation with all seven fields.
- Every failure has a machine code and the caller's move.
- One example request and response per operation, valid against the schema.
- The breaking change rule is written, and one real past change is classified with it.
- A check exists: a schema diff in CI, or a contract test that runs on both sides, and it fails when a field is renamed in the producer.
- The consumer list names every caller, or says explicitly that it is unknown with the discovery step to find them.

## Red flags

- A contract with no failure list.
- A retry with no idempotency key.
- Two error shapes in one system.
- "We will version it if needed" with no rule for what needs it.
- A consumer list that is a guess.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "Nobody else calls it" | Verify with logs before believing it. Then write down the day you checked. |
| "Adding a field is always safe" | Not for strict parsers, and not when the field name already means something else. |
| "The version number protects us" | Only if the old version keeps running. That is a cost, not a shield. |
| "Error messages are for humans, no need to specify" | The machine code is what callers branch on. Unspecified codes become guessing. |
