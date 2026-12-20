#!/usr/bin/env python3
"""Check an SVG architecture diagram for the structure the rules require.

Usage:
  python3 check-diagram.py diagram.svg [--expect labels.txt] [--max-nodes 20]

Checks, in order. Every failure is printed and the exit code is 1.
  1. The file is well formed XML.
  2. The root svg has width, height and viewBox.
  3. The root has a non empty title and desc.
  4. Every group with class="node" contains a shape and a text label.
  5. Every group with class="edge" contains a title (the verb) and a marker-end.
  6. No two node boxes overlap by more than 1 unit.
  7. Every text element sits inside the viewBox.
  8. When --expect is given, every label in that file appears in the diagram.
  9. The node count is at or under --max-nodes.

It does not see the render. Overlapping text inside a box, a colour that does
not print, and an arrow that crosses a box are found by looking at the PNG.
"""
import sys
import xml.etree.ElementTree as ET

SVG = "{http://www.w3.org/2000/svg}"


def attr(el, name, default=""):
    return el.get(name, default)


def box_of(el):
    try:
        x = float(attr(el, "x", "nan"))
        y = float(attr(el, "y", "nan"))
        w = float(attr(el, "width", "nan"))
        h = float(attr(el, "height", "nan"))
    except ValueError:
        return None
    if any(v != v for v in (x, y, w, h)):
        return None
    return (x, y, x + w, y + h)


def main():
    args = sys.argv[1:]
    if not args:
        print("usage: check-diagram.py diagram.svg [--expect labels.txt] [--max-nodes N]")
        return 2
    path = args[0]
    expect = None
    max_nodes = None
    i = 1
    while i < len(args):
        if args[i] == "--expect":
            expect = args[i + 1]
            i += 2
        elif args[i] == "--max-nodes":
            max_nodes = int(args[i + 1])
            i += 2
        else:
            print("unknown argument: " + args[i])
            return 2

    fails = []

    try:
        tree = ET.parse(path)
    except ET.ParseError as exc:
        print("FAIL xml: " + str(exc))
        return 1
    root = tree.getroot()

    if root.tag != SVG + "svg":
        fails.append("root element is not svg")

    for a in ("width", "height", "viewBox"):
        if not attr(root, a):
            fails.append("missing root attribute: " + a)

    vb = attr(root, "viewBox").replace(",", " ").split()
    if len(vb) == 4:
        try:
            vx, vy, vw, vh = [float(v) for v in vb]
        except ValueError:
            vx = vy = 0.0
            vw = vh = float("nan")
    else:
        vx = vy = 0.0
        vw = vh = float("nan")
        if vb:
            fails.append("viewBox does not have four numbers")

    title = root.find(SVG + "title")
    desc = root.find(SVG + "desc")
    if title is None or not (title.text or "").strip():
        fails.append("missing or empty title")
    if desc is None or not (desc.text or "").strip():
        fails.append("missing or empty desc")

    labels = []
    for t in root.iter(SVG + "text"):
        text = "".join(t.itertext()).strip()
        if text:
            labels.append(text)
    lowered = [l.lower() for l in labels]

    nodes = []
    edges = []
    for g in root.iter(SVG + "g"):
        cls = attr(g, "class").split()
        if "node" in cls:
            nodes.append(g)
        if "edge" in cls:
            edges.append(g)

    for g in nodes:
        name = attr(g, "id") or attr(g, "data-label") or "?"
        has_shape = any(child.tag in (SVG + "rect", SVG + "ellipse", SVG + "polygon") for child in g)
        has_text = any((("".join(c.itertext())).strip()) for c in g.iter(SVG + "text"))
        if not has_shape:
            fails.append("node without a shape: " + name)
        if not has_text:
            fails.append("node without a text label: " + name)

    for g in edges:
        verb = g.find(SVG + "title")
        if verb is None or not (verb.text or "").strip():
            fails.append("edge without a title (the verb): " + (attr(g, "id") or "?"))
        marked = any(child.get("marker-end") for child in g.iter())
        if not marked:
            fails.append("edge without marker-end (direction): " + (attr(g, "id") or "?"))

    boxes = []
    for g in nodes:
        for child in g:
            if child.tag in (SVG + "rect", SVG + "ellipse"):
                b = box_of(child)
                if b:
                    boxes.append((attr(g, "id") or "?", b))
    for a in range(len(boxes)):
        for b in range(a + 1, len(boxes)):
            (na, ba), (nb, bb) = boxes[a], boxes[b]
            ox = min(ba[2], bb[2]) - max(ba[0], bb[0])
            oy = min(ba[3], bb[3]) - max(ba[1], bb[1])
            if ox > 1 and oy > 1:
                fails.append("node boxes overlap: %s and %s" % (na, nb))

    if vw == vw:
        for t in root.iter(SVG + "text"):
            text = "".join(t.itertext()).strip()
            if not text:
                continue
            try:
                tx = float(attr(t, "x", "nan"))
                ty = float(attr(t, "y", "nan"))
            except ValueError:
                continue
            if tx != tx or ty != ty:
                continue
            if not (vx <= tx <= vx + vw and vy <= ty <= vy + vh):
                fails.append("text outside the viewBox: " + text)

    if expect:
        try:
            with open(expect, encoding="utf-8") as fh:
                wanted = [line.strip() for line in fh if line.strip()]
        except OSError as exc:
            print("FAIL cannot read expect file: " + str(exc))
            return 1
        for w in wanted:
            if w.lower() not in lowered:
                fails.append("missing label: " + w)

    if max_nodes is not None and len(nodes) > max_nodes:
        fails.append("%d nodes, over the limit of %d" % (len(nodes), max_nodes))

    print("nodes=%d edges=%d labels=%d" % (len(nodes), len(edges), len(labels)))
    if fails:
        for f in fails:
            print("FAIL " + f)
        return 1
    print("PASS " + path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
