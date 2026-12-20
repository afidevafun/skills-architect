---
name: arch-route-work
description: Route a design request to its skill, artifact and proof. Use when design work starts, when a request could take two paths, or when scope or evidence changes.
---

# Route design work

One entry point for design requests. It matches the request to a skill, names the artifact that skill produces, and writes the steps into the work list before anything is drawn or written.

## Use when

- A design request arrives and the skill is not obvious.
- Two skills could apply and choosing wrong costs a redraw.
- Scope, risk or required evidence changes mid-work.

## Do not use when

- The request is already routed and nothing changed. Go to the routed skill.
- The request is implementation work in a repository with no design decision in it.

## Step 1: Restate the request in one sentence

Write what will exist when this is done, not what to draw. If the sentence needs "and also", it is two requests.

## Step 2: Name the artifact and the proof

Every skill here produces a file. Name it, and name the check that shows the file is right.

- **Artifact:** the path under `docs/architecture/`.
- **Proof:** the check that reads it. A file that exists is not proof that its content is correct.

If no artifact can be named, the request is not ready. It goes to `arch-interview-constraints` first.

## Step 3: Pick the skill

| The request is | Skill | Artifact |
|---|---|---|
| Requirements, hard limits, non-negotiables are unclear | `arch-interview-constraints` | `docs/architecture/constraints.md` |
| Availability, latency, scale, cost, security, maintainability need numbers | `arch-define-quality-attributes` | `docs/architecture/quality-attributes.md` |
| Where the domain boundaries and invariants are | `arch-model-domain` | `docs/architecture/domain.md` |
| Which module depends on which, and who may know what | `arch-design-module-boundaries` | `docs/architecture/building-blocks.md` |
| A contract between two modules or services, and how it changes | `arch-design-interfaces` | `docs/architecture/contracts.md` |
| Schema, storage choice, consistency, migration and rollback | `arch-design-data` | `docs/architecture/data.md` |
| A choice between technologies, frameworks or services | `arch-choose-technology` | `docs/architecture/technology.md` |
| A design that needs attacking before it is locked | `arch-stress-test-design` | `docs/architecture/reviews/<date>-<topic>.md` |
| A decision whose change would reach other systems | `arch-assess-blast-radius` | `docs/architecture/reviews/<date>-<topic>-blast-radius.md` |
| A design to judge against the quality scenarios | `arch-review-architecture` | `docs/architecture/reviews/<date>-review.md` |
| An architectural rule that should be enforced, not documented | `arch-define-fitness-functions` | `scripts/arch-check.sh` and `docs/architecture/fitness.md` |
| A picture of the system: context, containers, components | `arch-diagram-system` | `docs/architecture/diagrams/*.svg` |
| A picture of a flow, or how data moves | `arch-diagram-flow` | `docs/architecture/diagrams/flow-*.svg` |
| A decision worth preserving with its alternatives | `arch-record-decision` | `docs/architecture/decisions/ADR-<n>-<slug>.md` |

Route to one primary skill. Add `arch-record-decision` when the choice would be expensive to reverse, and `arch-diagram-system` when the result changes what someone else must understand.

## Step 4: Write the work list

One line per unit, in `docs/architecture/plan.md`:

```
<unit> | done when <observable condition> | proof <command>
```

- Every line names an artifact and a check.
- A line whose proof is "the document exists" is not a unit. Name what the check reads.
- The last line runs `scripts/arch-check.sh` when the project has one.

## Step 5: Keep the index true

`docs/architecture/architecture.md` is the index. When a skill writes a new artifact, its entry is added in the same change, with a link and one line saying what it decides. An index that lists a file that does not exist, or omits one that does, is a defect this skill owns.

## Rules

- No artifact before a restated request and a named check.
- One primary skill per request. A design that needs five skills in one turn was not restated tightly enough.
- A decision that changes an external contract, a schema or a dependency direction routes through `arch-record-decision` in the same change.
- Assumptions go in the work list, marked as assumptions.

## Exit criteria

- The request is restated in one sentence.
- The artifact path and its check are named.
- `docs/architecture/plan.md` has one line per unit with a condition and a command.
- `docs/architecture/architecture.md` links every artifact that exists.
- `grep -c "](.*)" docs/architecture/architecture.md` matches the number of files in `docs/architecture/`, or the difference is explained in the same file.
- `scripts/arch-check.sh` exits zero, when the project has one.

## Red flags

- Drawing before the artifact and its check are named.
- A work list whose proof is "the document exists".
- An index that points at a file nobody wrote.
- A design decision taken inside a diagram with no `arch-record-decision`.
- Re-routing every turn instead of working the list.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "The design is obvious, routing is overhead" | The artifact and its check are the part that is not obvious, and they take one line. |
| "I will write the plan after drawing" | Drawing is a unit. Route it, then plan from what it found. |
| "This touches five areas, so I will run five skills" | Run one, finish its exit criteria, then route again. |
| "The document exists, so it is done" | A file that exists and says nothing testable is a placeholder. |
