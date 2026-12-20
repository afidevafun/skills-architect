---
name: arch-design-module-boundaries
description: Decide which module may depend on which, and what crosses. Use when placing new code, splitting a package, or fixing a dependency cycle.
---

# Design module boundaries

Turns domain boundaries into code boundaries: a dependency direction, a rule for what crosses, and a check that fails when the rule breaks.

## Use when

- New code needs a home and two packages could hold it.
- A dependency cycle exists, or a build takes too long because everything imports everything.
- A domain boundary exists on paper and not in the import graph.

## Do not use when

- The boundary is a network boundary between services. That is `arch-design-interfaces`.
- The question is what data is stored. That is `arch-design-data`.

## Steps

1. **Take the boundaries from `docs/architecture/domain.md`.** If it does not exist, run `arch-model-domain` first. Module boundaries that do not trace to a domain boundary are folders with opinions.
2. **Draw the allowed edges.** A short list, written as "may depend on". Everything not listed is forbidden.
3. **Pick the layer order.** Dependencies point one way: outer knows inner, never the reverse. Domain at the center, adapters at the edge.
4. **Decide what crosses.** A module may expose: a type, a function, an event. It may not expose its storage, its ORM entities, or its framework types.
5. **Put the rule in a check.** A rule enforced by review is a rule that decays. See `arch-define-fitness-functions`.
6. **Name the escape hatch.** Where the rule is broken on purpose, and for how long.

## Dependency rules that hold up

| Rule | Why | Check it with |
|---|---|---|
| Domain has no framework imports | Framework churn does not reach the rules | import scan on the domain package |
| Domain has no I/O | Rules stay testable without a database | scan for the driver, client and file modules |
| Adapters depend on domain, never the reverse | Keeps the direction | import graph |
| Two modules share a type only through a published one | Stops accidental coupling | scan for imports of internal paths |
| No cycles | A cycle means one boundary is wrong | dependency cycle check in CI |

## Coupling level

Name the level you accept between two modules. Higher levels cost more on every change.

1. **Message:** one module calls another with data.
2. **Shared type:** both import the same struct.
3. **Shared state:** both read the same table or cache.
4. **Shared lifecycle:** both must deploy together.
5. **Shared code path:** both are in the same function.

Level 4 and 5 across a domain boundary is a defect, not a trade-off. Level 3 needs a named owner and a written reason.

## The dependency table

In `docs/architecture/building-blocks.md`:

| Module | May depend on | Must not depend on | Owns | Exposes |
|---|---|---|---|---|

"Exposes" is the public surface. Anything not listed is internal, and the internal path is named so the check can scan for it.

## Escape hatches

| Break | Where | Why | Removed by |
|---|---|---|---|

An escape hatch with no removal condition is permanent. Write the condition as something observable: a date, a version, a deleted table.

## Exit criteria

- `docs/architecture/building-blocks.md` has the dependency table and the escape hatch table.
- Every module traces to a boundary in `docs/architecture/domain.md`.
- Every edge has a coupling level, and no boundary edge sits at level 4 or 5.
- The internal path of every module is named, so the check can scan for imports of it.
- A check exists that fails on a forbidden import: `scripts/arch-check.sh` contains one assertion per rule, and running it with a deliberately added forbidden import makes it exit non-zero.
- `git diff` shows the deliberately added import reverted.

## Red flags

- A cycle explained as "they need each other".
- A domain package importing the web framework.
- A shared "common" or "utils" package that everything imports.
- A rule that only lives in a wiki.
- An escape hatch older than the module it bypasses.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "It is one package, boundaries are ceremony" | One package still has import rules. The check is ten lines. |
| "We will extract it into a service later" | Extraction is cheap when the boundary exists in code, and a rewrite when it does not. |
| "The shared utils package avoids duplication" | It usually duplicates ownership. Two callers, one owner, no boundary. |
| "The check would be flaky" | Import scanning is deterministic. What is flaky is review attention. |
