# 12. Keep the order total in the order service

- Status: accepted
- Date: 2026-03-14
- Deciders: platform lead, payments lead
- Related: `docs/architecture/data.md`, ADR-9

## Context

Checkout computes a total in the browser, the order service stores a total, and the payments service recomputes one before charging. Three implementations produced a one cent difference in 0.4% of orders last quarter, all of them on discount stacking.

Constraint: the payment provider requires the charged amount to match the stored order total to the cent.
Quality scenario 1 (rank 1): an order's charged amount equals the stored total, checked on every order.

## Options

| Option | What it means | Cost | Risk | Reversible |
|---|---|---|---|---|
| A: order service owns the total | One function, everyone reads it | Two days | Payments must call order before charging | Yes, a flag |
| B: shared pricing library | All three call the same code | One week | Three deploy cycles per pricing change | Partly, it becomes load bearing |
| C: payments recomputes last | Keep three, reconcile nightly | One day | Charges stay wrong until the nightly run | Yes |

## Decision

The order service computes and stores the total. Checkout reads it. Payments charges the stored value and refuses to charge if it differs from its own recomputation, which is kept as an assertion, not a source.

## Consequences

- Easier: one place to change a discount rule, one value to audit.
- Harder: payments now depends on an order service call inside the charge path, so its latency budget includes that call.
- Forbidden: computing a total outside the order service.
- Check: `scripts/arch-check.sh` rule `pricing-single-source` fails if any other module imports the pricing module directly.

## Rejected options

- B lost because three deploy cycles per rule change is the exact cost that produced the drift.
- C lost because a wrong charge stands for up to a day, and the provider's dispute window is not the issue, the customer's trust is.
