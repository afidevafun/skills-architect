---
name: arch-define-fitness-functions
description: Turn an architecture rule into a check that fails in CI. Use when a rule must hold over time, or when a rule lives only in a document.
---

# Define fitness functions

An architectural rule that nobody checks is a wish. This skill turns each rule into an executable check, wires it into CI, and proves the check can fail.

## Use when

- A dependency rule, a boundary, a latency goal or a schema rule must hold as the code changes.
- A rule exists in a document and has already been broken once.
- A review found the same class of problem twice.

## Do not use when

- The rule cannot be observed from the code, the schema or a running system. Write it as a review step instead.
- The check would be a unit test of one function. That belongs in the test suite.

## Steps

1. **Take one rule from the architecture artifacts.** Each rule has a source: a dependency rule, a quality scenario, a data invariant, a contract rule.
2. **Choose the mechanism.** Static scan, schema check, contract test, load test, or a metric query. Pick the cheapest one that actually observes the rule.
3. **Write the check so it fails loudly.** Exit non-zero, print the offending file and line, print the rule it enforces.
4. **Prove it can fail.** Introduce the violation on purpose, run the check, see it fail, revert.
5. **Wire it into CI on every change**, with a timeout.
6. **Write down what a failure means and who fixes it.**

## Mechanisms

| Mechanism | Observes | Cost | Fits |
|---|---|---|---|
| Import scan | Which module imports which | Milliseconds | Dependency rules, framework isolation |
| Forbidden pattern scan | A call, a name, a config key | Milliseconds | Direct database access from a view, a hardcoded region |
| Schema check | Tables, columns, nullability, index presence | Seconds | Data invariants, migration state |
| Contract test | Producer against consumer expectations | Seconds | Interface compatibility |
| Load test at a fixed profile | Latency and error rate | Minutes | Top latency and throughput scenario |
| Metric query over a window | Error budget, lag, saturation | Seconds | Availability, freshness |
| Snapshot of a generated graph | The whole dependency picture | Seconds | Cycles, coupling drift |

## Writing the check

- One file per rule, or one file with one function per rule and a runner that names each. Not one giant script that stops at the first failure.
- Each check prints: `RULE <id> <description>` then, on failure, `FAIL <file>:<line> <what>`, then a non-zero exit.
- No network access unless the rule is about the network. A flaky check gets disabled, and a disabled check is not a rule.
- A timeout on anything that is not a scan.

Example shape, language neutral:

```bash
run_rule "domain-no-io" "the domain package imports no database driver" \
  'scan_imports src/domain --forbid pg,redis,mysql'
```

## The rule table

In `docs/architecture/fitness.md`:

| Rule id | Rule | Source artifact | Mechanism | Runs | Failure means |
|---|---|---|---|---|---|

"Source artifact" is the file the rule came from. A rule with no source is an invention and gets deleted or added to the architecture first.

## Coverage

A rule that is not checked is a gap. Write the gap down rather than leaving it implied:

| Rule | Checked | If not, why | Reviewed by |
|---|---|---|---|

## Exit criteria

- `scripts/arch-check.sh` exists, is executable, and exits zero on the current tree.
- `docs/architecture/fitness.md` has the rule table and the coverage table.
- Every rule in the table has a source artifact that exists.
- For each check, the deliberate violation was introduced, the check failed, and the revert is in the history. The failure output is pasted into the review file.
- CI runs the script on every change, and a failing run blocks the merge.
- The script runs in under the CI timeout, and the timeout is stated.

## Red flags

- A check that has never failed.
- A check with no timeout.
- A rule table with no source artifact.
- A check that reports a count with no file and line.
- The check exists and CI does not run it.
- A rule enforced by a lint rule with an ignore comment everywhere.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "Review will catch it" | Review caught it once. That is why the check exists. |
| "The check is too slow" | An import scan is milliseconds. If it is slow, it is measuring the wrong thing. |
| "We will add it after the deadline" | Then the rule is unenforced during the period it matters most. |
| "It passes, so the rule holds" | A check that cannot fail passes for the wrong reason. Prove the failure. |
