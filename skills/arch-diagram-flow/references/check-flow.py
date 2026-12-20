#!/usr/bin/env python3
"""Check an SVG flow diagram for the structure the rules require.

Usage:
  python3 check-flow.py flow.svg [--max-steps 15]

Checks, in order. Every failure is printed and the exit code is 1.
  1. The file is well formed XML.
  2. The root svg has width, height and viewBox.
  3. The root has a non empty title and desc.
  4. Every group with class="step" has a shape and a text label.
  5. Step numbers in data-step are unique and run 1..n.
  6. Every edge has data-from and data-to, a title (the condition or verb) and marker-end.
  7. Every edge points at a step that exists.
  8. Every step except the terminal ones has an outgoing edge.
  9. Every step marked class="decision" has at least two outgoing edges with distinct titles.
 10. Every step is reachable from step 1.
 11. A terminal step is marked data-terminal="true", and there is at least one.
 12. The step count is at or under --max-steps.

It does not see the render. Crossing arrows, clipped text and an unreadable
colour are found by looking at the PNG.
"""
import sys
import xml.etree.ElementTree as ET

SVG = "{http://www.w3.org/2000/svg}"


def attr(el, name, default=""):
    return el.get(name, default)


def main():
    args = sys.argv[1:]
    if not args:
        print("usage: check-flow.py flow.svg [--max-steps N]")
        return 2
    path = args[0]
    max_steps = None
    if len(args) >= 3 and args[1] == "--max-steps":
        max_steps = int(args[2])

    fails = []
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as exc:
        print("FAIL xml: " + str(exc))
        return 1

    for a in ("width", "height", "viewBox"):
        if not attr(root, a):
            fails.append("missing root attribute: " + a)
    title = root.find(SVG + "title")
    desc = root.find(SVG + "desc")
    if title is None or not (title.text or "").strip():
        fails.append("missing or empty title")
    if desc is None or not (desc.text or "").strip():
        fails.append("missing or empty desc")

    steps = {}
    for g in root.iter(SVG + "g"):
        cls = attr(g, "class").split()
        if "step" not in cls:
            continue
        sid = attr(g, "data-step") or attr(g, "id")
        if not sid:
            fails.append("step without data-step")
            continue
        if sid in steps:
            fails.append("duplicate step number: " + sid)
        steps[sid] = g
        if not any(c.tag in (SVG + "rect", SVG + "ellipse", SVG + "polygon") for c in g):
            fails.append("step without a shape: " + sid)
        if not any(("".join(c.itertext())).strip() for c in g.iter(SVG + "text")):
            fails.append("step without a text label: " + sid)

    numeric = []
    for sid in steps:
        try:
            numeric.append(int(sid))
        except ValueError:
            fails.append("step number is not a number: " + sid)
    numeric.sort()
    if numeric and numeric != list(range(1, len(numeric) + 1)):
        fails.append("step numbers are not 1..n: " + str(numeric))

    out_edges = {}
    edge_titles = {}
    for g in root.iter(SVG + "g"):
        if "edge" not in attr(g, "class").split():
            continue
        frm = attr(g, "data-from")
        to = attr(g, "data-to")
        eid = attr(g, "id") or (frm + "->" + to)
        t = g.find(SVG + "title")
        verb = (t.text or "").strip() if t is not None else ""
        if not frm or not to:
            fails.append("edge without data-from or data-to: " + eid)
            continue
        if not verb:
            fails.append("edge without a title: " + eid)
        if not any(c.get("marker-end") for c in g.iter()):
            fails.append("edge without marker-end: " + eid)
        if frm not in steps:
            fails.append("edge from an unknown step: " + eid)
        if to not in steps:
            fails.append("edge to an unknown step: " + eid)
        out_edges.setdefault(frm, []).append(to)
        edge_titles.setdefault(frm, []).append(verb)

    terminals = [sid for sid in steps if not out_edges.get(sid)]
    for sid in steps:
        if out_edges.get(sid):
            continue
        if attr(steps[sid], "data-terminal") != "true":
            fails.append("step has no outgoing edge and is not marked data-terminal: " + sid)
    if not terminals:
        fails.append("no terminal step")
    for sid in steps:
        if attr(steps[sid], "data-terminal") == "true" and out_edges.get(sid):
            fails.append("terminal step has an outgoing edge: " + sid)

    for sid in steps:
        if "decision" in attr(steps[sid], "class").split():
            verbs = [v for v in edge_titles.get(sid, []) if v]
            if len(out_edges.get(sid, [])) < 2:
                fails.append("decision with fewer than two branches: " + sid)
            if len(set(verbs)) != len(verbs):
                fails.append("decision with two branches sharing a label: " + sid)

    if "1" in steps:
        seen = set()
        stack = ["1"]
        while stack:
            cur = stack.pop()
            if cur in seen:
                continue
            seen.add(cur)
            for nxt in out_edges.get(cur, []):
                stack.append(nxt)
        for sid in steps:
            if sid not in seen:
                fails.append("step not reachable from step 1: " + sid)
    else:
        fails.append("no step 1")

    if max_steps is not None and len(steps) > max_steps:
        fails.append("%d steps, over the limit of %d" % (len(steps), max_steps))

    print("steps=%d edges=%d terminals=%d" % (len(steps), sum(len(v) for v in out_edges.values()), len(terminals)))
    if fails:
        for f in fails:
            print("FAIL " + f)
        return 1
    print("PASS " + path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
