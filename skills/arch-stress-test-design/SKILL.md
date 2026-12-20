---
name: arch-stress-test-design
description: Attack a design with adversarial review before it locks. Use when a design looks settled, when it is large, or when one person's opinion is carrying it.
---

# Stress test the design

Puts the design in front of hard questions and competing shapes before it becomes expensive. The output is a design that survived, or a better one that replaced it.

## Use when

- A design is about to be locked and nobody has tried to break it.
- The design is large, novel, or crosses a boundary with an outside party.
- One person proposed it and the room is agreeable.

## Do not use when

- The design is a small addition inside an existing boundary.
- The question is whether it meets the quality goals. That is `arch-review-architecture`.

## Steps

1. **Frame the artifact and the rubric.** Name the exact artifact under test. Write three to six criteria that a reader could grade, each with what a pass looks like.
2. **Generate at least two different shapes.** Not variations of one. A different shape changes what owns state or where the boundary sits. Separate file per shape.
3. **Cross-judge.** The judge is not the author of the shape it grades, and not from the same team when that is possible. Grade each criterion per shape, with the reason in one line.
4. **Pick a base by criterion, not by feel.** Name the criterion that decided it.
5. **Graft by hand.** Take one or two things from the losing shapes that beat the base. One or two, not a merge of everything.
6. **Write the synthesis.** Base, verdict, grafts, what was rejected and why, where the judges agreed, what dropped out.
7. **Verify the result.** Run the check that would fail if the chosen shape is wrong: a load run, a constraint check, a boundary scan.

## The attack list

Ask each one and write the answer. An unanswered attack is a finding.

| Attack | Question | Typical finding |
|---|---|---|
| Scale | What breaks first at 10x, and is that the part you would choose to break | The shared database |
| Failure | One dependency is down for an hour. What still works | Everything returns 500 |
| Data | The same write arrives twice. What happens | Duplicate order |
| Boundary | Who else must deploy when this changes | Four services |
| Cost | What does the bill do at 3x | The egress line |
| Security | What can an authenticated user reach that they should not | Everything, by id |
| Operability | How do you know it is broken before a customer says so | No metric |
| Reversal | What does undoing this cost after a month of data | A migration and a rewrite |
| Simplest alternative | What is the smallest thing that meets the top quality scenario | A table and a cron job |
| Absence | What if we did nothing | The problem is not real yet |

## Rubric criteria that grade

Each criterion has one observable test:

| Bad criterion | Graded version |
|---|---|
| Scalable | At 10x current write volume, p95 write latency stays under 200 ms with one replica added |
| Maintainable | A new engineer adds a field to the contract by following the documented steps, in under a day |
| Secure | No service holds a credential for a system it does not call |
| Simple | The number of moving parts, counted, against the alternative |

## Exit criteria

- `docs/architecture/reviews/<date>-<topic>.md` has: the framed artifact, the rubric with 3 to 6 graded criteria, one section per shape, the per-criterion scores with reasons, the chosen base and the criterion that decided it, the grafts, the rejected items with reasons, the verification result.
- At least two genuinely different shapes are recorded, each in its own file.
- The judge for each shape is named, and is not its author.
- Every attack in the list has an answer or is listed as an open finding.
- The verification command and its output are in the file.
- The chosen design's artifacts are updated, and `docs/architecture/architecture.md` links the review.

## Red flags

- Two shapes that differ in naming.
- A judge who is the author.
- A score with no reason.
- A synthesis that takes the best of everything and owns nothing.
- No verification step after the pick.
- The review is written after the decision shipped.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "There is no time for two shapes" | One shape and no comparison is how a design gets locked by whoever spoke first. |
| "We all agree already" | Agreement in a room of one author is not review. |
| "The judge is busy" | Then the review is not done. An author grading itself grades the effort, not the design. |
| "We will stress test after the prototype" | The prototype is where the shape hardens. Attack before, verify after. |
