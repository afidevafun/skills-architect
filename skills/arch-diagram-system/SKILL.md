---
name: arch-diagram-system
description: Draw context, container and component diagrams as SVG. Use when someone must understand the parts and who calls whom without reading code.
---

# Diagram the system

Produces the structural pictures: what is outside the system, what it is made of, and what lives inside one of those parts. Each one is a real SVG file, checked by a script and looked at as an image before it counts.

## Use when

- A reader needs the shape of the system: context, containers, or one container's components.
- A new boundary, service or external dependency changes what someone must understand.
- A review needs a picture that matches `docs/architecture/building-blocks.md`.

## Do not use when

- The question is what happens in what order, or how data moves through a flow. That is `arch-diagram-flow`.
- The content is three boxes. Write the list.

## One level per file

Never mix levels in one picture. A box inside a box inside a box is unreadable and hides the boundary that matters.

| Level | File | Shows | Count limit |
|---|---|---|---|
| Context | `system-context.svg` | The system as one box, the people and systems around it | 12 boxes |
| Container | `system-container.svg` | The deployable units inside: apps, services, stores, queues | 20 boxes |
| Component | `system-component-<container>.svg` | The modules inside one container | 15 boxes |

Rules per level:

- **Context:** no technology, no database, no protocol. If a reader asks "which service", the picture is at the wrong level.
- **Container:** a box is something that runs on its own: a process, a store, a queue, a scheduled job. Not a library and not a class.
- **Component:** all boxes are inside the named container, and the container is named in the title.

## The file contract

Hand written SVG, because it diffs, it renders on the repository page, and it needs no toolchain. The structure is fixed so the checker can read it:

```xml
<svg xmlns="http://www.w3.org/2000/svg" width="900" height="520" viewBox="0 0 900 520">
  <title>Container diagram for the order platform</title>
  <desc>One or two sentences saying what the picture shows.</desc>
  <defs><marker id="arrow" .../></defs>
  <g class="node" id="api">    <rect .../> <text .../> </g>
  <g class="node external" id="payments"> ... </g>
  <g class="edge" id="e1">     <title>calls</title> <line marker-end="url(#arrow)"/> <text>calls</text> </g>
  <g class="legend" id="legend"> ... </g>
</svg>
```

- `class="node"` for every box, with a shape and at least one `<text>` label.
- `class="node external"` and a dashed stroke for anything outside the team's control.
- `class="edge"` for every arrow, with a `<title>` holding the verb and `marker-end` for direction.
- Every arrow says what it does: calls, reads, writes, publishes, delivers. An unlabelled arrow is a guess.
- Labels at 12px or larger. A diagram that needs zooming fails on paper and in a review.
- `width`, `height` and `viewBox` on the root, so the file scales and so the checker can bound it.

## Step 1: List the elements before drawing

| Element | Level | Inside or outside | What it owns |
|---|---|---|---|

Write this list first. It comes from `docs/architecture/domain.md` and `docs/architecture/building-blocks.md`, and the names must match those files exactly. A diagram with names that appear nowhere else is decoration.

## Step 2: Draw, then check the structure

```
python3 skills/arch-diagram-system/references/check-diagram.py \
  docs/architecture/diagrams/system-container.svg --max-nodes 20
```

The checker proves: valid XML, root attributes, non empty title and desc, every node has a shape and a label, every edge has a verb and a direction, no two node boxes overlap, every label sits inside the canvas. A PASS is the structural check, not the visual one.

## Step 3: Render it and look at the picture

A structure check cannot see the render. Render the file and look at it:

```
google-chrome --headless --disable-gpu --no-sandbox --hide-scrollbars \
  --screenshot=/tmp/diagram.png --window-size=900,520 \
  file://$PWD/docs/architecture/diagrams/system-container.svg
```

Then open `/tmp/diagram.png` and check, with your own eyes:

- No label is clipped at an edge or hidden under a shape.
- No arrow runs through a box, and no two arrows are hard to tell apart.
- A label sits beside its line, not on top of the arrowhead.
- The reading order is obvious: the flow goes one way and does not snake.
- The legend explains every visual difference in use: dashed, colour, arrow kind.

Fix the file and render again. A diagram that was not looked at is a claim, not a picture. If no renderer is available, say so in the report rather than reporting the diagram as checked.

## Step 4: Wire it in

- The file is linked from `docs/architecture/architecture.md` with one line saying what it answers.
- The element list lives beside the diagram in the same directory as `<name>.md`, so the next change starts from the list, not from the picture.

## Exit criteria

- The SVG exists at `docs/architecture/diagrams/<name>.svg` for the level it claims.
- `check-diagram.py` exits zero, and its output is pasted into the review file.
- A PNG render exists and was inspected. The list of what was checked is written in the report, including anything found and fixed.
- The element list exists, and every name in it matches `building-blocks.md`.
- The diagram is linked from `docs/architecture/architecture.md`.
- The box count is within the limit for its level.

## Red flags

- Mixed levels: a database inside a context diagram.
- Arrows with no verb.
- A diagram that was declared finished without a render.
- Names in the picture that exist in no other artifact.
- Colour as the only way to tell two kinds of box apart.
- A component diagram for a container nobody can name.

## Common rationalizations

| Rationalization | Reality |
|---|---|
| "The tool exports it, so it must be right" | The exporter draws what it was given. Overlap and clipping are visible only in the render. |
| "It renders, so it is correct" | A render can be ugly and a diagram wrong. The element list and the checker cover the content. |
| "One big diagram is easier to keep in sync" | One big diagram is the one nobody updates. Level per file is what keeps it true. |
| "SVG is a binary blob to most people" | SVG is text. It diffs, and a reviewer can read the labels in the pull request. |
