---
name: arch-review-architecture
description: Judge a design against its scenarios and its trade-offs. Use when an architecture must be evaluated, approved, or compared before building.
---

# Review architecture

Judges a design against the scenarios it was written for. The output is a verdict with findings that have a location, a severity and an owner, not a list of opinions.

## Use when

- A design is submitted for approval, or compared against another.
- A system has been running for a while and its architecture is in question.
- A quality scenario is failing and nobody knows which part to change.

## Do not use when

- The design is still being formed. That is `arch-stress-test-design`.
- The review is of code style. That is a code review, not this.

## Steps

1. **Read the artifacts.** `constraints.md`, `quality-attributes.md`, `domain.md`, `building-blocks.md`, `contracts.md`, `data.md`, and the decisions. A review without them is a reading of a diagram.
2. **Build the scenario matrix.** Each ranked quality scenario against each part of the design. Mark: satisfied, at risk, not addressed.
3. **Find the trade-off points.** Where two scenarios pull apart, and which one the design chose. A design that never chooses is a design that will choose by accident later.
4. **Test the risks.** For each "at risk", write the concrete failure and how it would be seen.
5. **Write findings with a location and a severity.**
6. **Give a verdict.** Approve, approve with conditions, or reject. With conditions means each condition has an owner and a date.

## The scenario matrix

| Scenario (rank) | Part of design | Satisfied | At risk | Not addressed | Why |
|---|---|---|---|---|---|

A row with "not addressed" is a finding unless the scenario was dropped on purpose, in which case the decision record says so.

## Severity

| Severity | Test | Who must act |
|---|---|---|
| Blocker | The top ranked scenario cannot be met, or data can be lost or exposed | The design changes before build |
| High | A stated scenario fails under a condition that will happen | Before the next release |
| Medium | A scenario is at risk and the mitigation is unproven | Tracked, with a check |
| Low | A stated preference, not a scenario | Optional |

Severity is about the scenario, not about how hard the fix is. A hard fix for a low severity issue stays low.

## Finding format

```markdown
### <finding title>
- Severity: blocker | high | medium | low
- Where: <file, section, diagram, or system>
- Scenario: <which ranked scenario this breaks>
- Failure: <what happens, concretely>
- Evidence: <command output, trace, or a cited line>
- Fix: <the change, and what it costs>
- Owner and date:
```

A finding with no scenario behind it is a preference. Label it as one, in a separate section, and do not let it block.

## Trade-off points

For each one, write four lines:

- The two goals in tension, by rank.
- Which one this design favours.
- What it gives up, concretely.
- What would make the other choice correct.

The fourth line is what a reviewer adds most often and what a design most often omits.

## Verdict

```markdown
Verdict: approve | approve with conditions | reject
Conditions: <each one with owner and date>
```

- Approve with conditions is the normal verdict. A clean approve on a large design is suspicious.
- A reject names the finding that must be redesigned and the criterion that failed.

## Exit criteria

- `docs/architecture/reviews/<date>-review.md` has the scenario matrix, the trade-off points, the findings with severity, the preferences separated from the findings, and a verdict.
- Every finding cites a ranked scenario, or is labeled a preference.
- Every finding has a location and an owner.
- Every condition has a date.
- At least one scenario was tested against the running system or a measurement, not only read from the document.
- The review is linked from `docs/architecture/architecture.md`.

## Red flags

- Findings with no location.
- A review that only reads the diagram.
- Everything is a blocker, or nothing is.
- A verdict with no conditions on a design nobody has measured.
- Preferences mixed into the findings.
- The reviewer is the author of every artifact under review.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "The design looks reasonable" | Reasonable is a feeling. The matrix is the review. |
| "We will find the problems in production" | Then the review is a formality and should be dropped, not faked. |
| "There are too many findings to fix" | Rank by severity against the scenarios. Most findings are low. |
| "The author knows best" | The author knows the design. The reviewer knows what it will cost. |
