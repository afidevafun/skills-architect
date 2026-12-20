---
name: arch-diagram-flow
description: Draw a numbered flow or data path the reader can follow. Use when order, branches or the path of data must be visible, not just the parts.
---

# Diagram a flow

Produces the pictures that show sequence: a request through its branches, or data from its source to its store. One flow per file, numbered steps, every branch labelled, and a real SVG that was rendered and looked at.

## Use when

- A reader must see what happens in order, including the branches and the failure paths.
- A review needs the path a request or a piece of data takes.
- A design has a failure mode that is invisible in the structural diagram.

## Do not use when

- The question is what the parts are and who calls whom. That is `arch-diagram-system`.
- The flow is three steps with no branch. Write the list.

## Pick the kind first

| Kind | Use when | File |
|---|---|---|
| Flowchart | Branches, retries, and different endings matter | `flow-<name>.svg` |
| Sequence | Several parties take turns and the order of messages is the point | `flow-<name>.svg` with lanes |
| Data flow | Where data is created, stored, copied and deleted is the point | `data-<name>.svg` |

A data flow has different rules from a control flow: every arrow carries a named datum, and every store is marked with what it holds and how sensitive it is.

## Rules that make a flow readable

- **Number the steps.** A reader refers to "step 4" in review, and a finding can point at it.
- **One flow per file.** Two flows in one picture is two pictures.
- **Every decision has at least two labelled branches.** A box with one exit is not a decision.
- **Every flow has at least one terminal step**, and the failure terminals are drawn, not implied.
- **No more than 15 steps.** Beyond that, split by phase and link the two files.
- **Say who does each step** in the step text or a lane: the client, the service, the queue consumer.
- **No hidden step.** If a retry, a lock or a timeout exists in the design, it appears.

## The file contract

Same conventions as the structural diagram, with flow fields:

```xml
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="760" viewBox="0 0 900 760">
  <title>Flow for placing an order</title>
  <desc>Nine steps from checkout to the order placed event, with the out of stock and payment refused branches.</desc>
  <g class="step" data-step="1" id="s1"> <rect/> <text>1. ...</text> </g>
  <g class="step decision" data-step="3" id="s3"> ... </g>
  <g class="step" data-step="7" data-terminal="true" id="s7"> ... </g>
  <g class="edge" id="f3-4" data-from="3" data-to="4"> <title>in stock</title> <line marker-end="url(#arrow)"/> </g>
</svg>
```

- `data-step` numbers run 1 to n with no gaps.
- `class="decision"` on a step with more than one exit.
- `data-terminal="true"` on a step with no exit.
- `data-from` and `data-to` on every edge, so the graph can be checked as a graph.
- The `<title>` on an edge is the condition or the verb, and it is also printed as a visible label.

## Step 1: Write the step list before drawing

| Step | Who | Action | On failure |
|---|---|---|---|

This table is the diagram's source. If a step cannot be written in one line, it is two steps.

## Step 2: Check the structure

```
python3 skills/arch-diagram-flow/references/check-flow.py \
  docs/architecture/diagrams/flow-place-order.svg --max-steps 15
```

The checker proves: valid XML, root attributes, title and desc, every step has a shape and a label, numbers run 1 to n, every edge has a source, a target, a label and a direction, every edge points at a step that exists, every non terminal step has an exit, every decision has two branches with different labels, every step is reachable from step 1, and at least one terminal exists.

It also catches the two mistakes that matter most: an unreachable step, and a decision with one exit.

## Step 3: Render it and follow it with your eyes

```
google-chrome --headless --disable-gpu --no-sandbox --hide-scrollbars \
  --screenshot=/tmp/flow.png --window-size=900,760 \
  file://$PWD/docs/architecture/diagrams/flow-place-order.svg
```

Open the PNG and walk the flow from step 1 to each terminal. Check:

- Every arrowhead points the way the reader must go, and no line crosses a box.
- Branch labels sit beside their line, near the decision they leave, not on the arrowhead.
- The failure path is visually distinct, and it ends somewhere named.
- Nothing is clipped at the canvas edge, and no text runs outside its box.
- A reader who knows nothing can say where the flow ends without reading the document.

Fix and render again. Report what the render showed. Do not report a flow as checked if the PNG was never opened.

## Exit criteria

- The SVG exists at `docs/architecture/diagrams/flow-<name>.svg` or `data-<name>.svg`.
- `check-flow.py` exits zero, and its output is in the review file.
- The step table exists beside the diagram and matches the labels in the file.
- A PNG render was inspected, and the report says what was seen and what was fixed.
- Every terminal is named, and the failure terminals appear in `docs/architecture/quality-attributes.md` or a decision record as handled cases.
- The diagram is linked from `docs/architecture/architecture.md`.

## Red flags

- A decision with one arrow out.
- A retry or timeout in the design that is missing from the picture.
- Step numbers that skip, repeat or were renumbered by hand.
- A failure path that stops at a box called "error".
- Two flows in one file.
- A data flow with no sensitivity marking on the stores.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "The happy path is the point" | The failure path is where the review findings live. Draw it or it will be discovered in production. |
| "The arrows are obvious" | An unlabelled arrow is read differently by every reader, and the difference is the defect. |
| "I will fix the layout later" | A layout nobody looked at is a layout with two overlapping boxes. |
| "The step list and the diagram drift, it is fine" | Then the picture lies about the design. Update both in one change. |
