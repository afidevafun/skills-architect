---
name: arch-define-quality-attributes
description: Turn quality goals into scenarios a test can check. Use when availability, latency, scale, cost, security or maintainability must be decided before design.
---

# Define quality attributes

A quality goal without a number and a stimulus is a mood. This skill writes scenarios that a test, a dashboard or a reviewer can check, and orders them so trade-offs are visible.

## Use when

- A design must justify itself on performance, availability, cost, security or maintainability.
- Two goals pull against each other and nobody has said which wins.
- A review needs something to judge against.

## Do not use when

- The goals are already written as scenarios with numbers. Read them and go to `arch-review-architecture`.
- The work has no quality goal beyond "it works".

## Write scenarios, not adjectives

A scenario has six parts. If one is missing, the scenario cannot be checked.

| Part | Question | Bad | Good |
|---|---|---|---|
| Source | Who or what starts it | users | 200 concurrent clients on the checkout page |
| Stimulus | What arrives | load | 12 checkout submissions per second, sustained 10 minutes |
| Artifact | What part is affected | the system | the order service and its database |
| Environment | Under what conditions | normal | one database node down for maintenance |
| Response | What the system must do | stay fast | accept the order, return an id within 400 ms at p95 |
| Measure | How it is checked | fast enough | p95 from load test in CI, weekly |

## Rank the goals

Pick at most five. Order them, because a design that satisfies all five equally satisfies none.

| Rank | Attribute | Scenario | Why this rank | Cost of missing it |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |

The rank is a decision. It goes to `arch-record-decision` when two goals genuinely conflict and the ranking chose one over the other.

## Name the trade-off points

Every pair below is a real tension. Write which way this design leans and what it gives up.

- Latency against consistency: read replicas are fast and stale.
- Availability against correctness: a queue accepts work it may later fail.
- Cost against resilience: the second region doubles the bill for a failure that may never come.
- Security against delivery speed: review, signing and least privilege cost days.
- Flexibility against simplicity: a plugin boundary pays rent forever.
- Observability against throughput: every span and log line is bytes and milliseconds.

A trade-off with no stated cost is a claim, not a design.

## Check the numbers against the constraint

- A latency goal under the network floor is not achievable; the round trip sets the floor.
- An availability goal with no budget for maintenance windows is unachievable by arithmetic: 99.9% allows 43 minutes a month.
- A cost goal with no per-unit price is a wish. Get the price or write unknown.
- A scale goal with no growth rate is a snapshot. Write the rate and the horizon.

## Exit criteria

- `docs/architecture/quality-attributes.md` has a ranked table of at most five attributes, each with a full scenario.
- Every scenario has all six parts filled with a number or a named condition.
- Every trade-off in the design names the goal it leans against and the cost.
- Each scenario names its check: a test, a dashboard, or a review step, and where it runs.
- The top scenario appears as a row in `docs/architecture/reviews/` at the next review, or in `scripts/arch-check.sh` when it can be automated.
- `grep -E "p[0-9]{2}|99\.|ms|rps|per second" docs/architecture/quality-attributes.md` returns at least one line per ranked attribute.

## Red flags

- "High availability" with no percentage.
- Averages instead of percentiles for latency.
- Five goals all ranked first.
- A trade-off described as a win on both sides.
- A scenario whose measure is a person's opinion.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "The numbers come later, once we measure" | Then write the number you will hold the design to, and mark it unmeasured. |
| "Everything is important" | Ranking is the decision. An unranked list cannot settle a conflict. |
| "We can have both fast and consistent" | At a cost. Name it, or the design is hiding it. |
| "Our SLA covers it" | A vendor SLA is not your availability. Your goal includes their downtime. |
