# skills-architect

15 agent skills for the Architect role: one path from a request with unknown limits to a design that was attacked, drawn, checked and recorded. Each skill is a directory under `skills/` holding a `SKILL.md`, and each one ends at an artifact under `docs/architecture/` plus the command that proves the artifact is right.

The design is only done when a file exists and a check passes on it. Every skill here names both.

## Skills

**Route**

- `arch-route-work`: match a request to its skill, its artifact and its proof, then write the steps down.

**Frame**

- `arch-interview-constraints`: extract the hard limits and the real goal before any drawing.
- `arch-define-quality-attributes`: turn quality goals into ranked scenarios with numbers a check can read.

**Model**

- `arch-model-domain`: name the concepts, the invariants and the boundaries where a word changes meaning.
- `arch-design-module-boundaries`: fix the dependency direction, what crosses a boundary, and the check that fails when it breaks.

**Decide**

- `arch-design-interfaces`: write the contract, the failures, the breaking change rule and the versioning path.
- `arch-design-data`: decide the owner, the shape, the consistency level, the migration and the rollback.
- `arch-choose-technology`: choose with weighted criteria, a five year cost and a stated exit path.

**Prove**

- `arch-stress-test-design`: attack the design with competing shapes and a judge who is not the author.
- `arch-assess-blast-radius`: find every system a change reaches, and the one fact that makes it safe.
- `arch-review-architecture`: judge the design against the scenarios, with findings that have a location and an owner.
- `arch-define-fitness-functions`: turn each rule into a check that fails in CI, and prove that it can fail.

**Draw**

- `arch-diagram-system`: context, container and component diagrams as SVG, checked by script and looked at as an image.
- `arch-diagram-flow`: numbered flows with their branches and failure paths, checked the same way.

**Record**

- `arch-record-decision`: record the decision, the rejected options and what it now costs.

## Install

```
npx skills add afidevafun/skills-architect --skill '*' -g -a claude-code -a pi -a hermes-agent -y
```

Drop `-g` to install into the current project instead of the user's home. Add `--list` to see the contents without installing anything.

Every skill registers as a command named after its directory: `/arch-stress-test-design` in Claude Code and Hermes, `/skill:arch-stress-test-design` in pi.

## What the skills produce

The path is fixed, so one skill's output is the next one's input.

```
docs/architecture/
  architecture.md          the index: goals, constraints, blocks, decisions, links
  plan.md                  the work list, one line per unit with its proof
  constraints.md           what cannot change, with a source
  quality-attributes.md    at most five ranked scenarios with numbers
  domain.md                terms, boundaries, invariants, context map
  building-blocks.md       modules, allowed edges, coupling levels
  contracts.md             operations, failures, breaking change rule
  data.md                  owners, shapes, consistency, migration, rollback
  technology.md            weighted criteria, cost, exit path
  fitness.md               each rule, its source, its check
  diagrams/*.svg           structural and flow pictures
  decisions/ADR-*.md       one file per decision
  reviews/*.md             stress tests, blast radius, architecture reviews
scripts/arch-check.sh      one assertion per architectural rule, run in CI
```

Two checkers ship with the diagram skills and read the SVG as a graph, not as a picture:

- `skills/arch-diagram-system/references/check-diagram.py` checks the structure of a context, container or component diagram.
- `skills/arch-diagram-flow/references/check-flow.py` checks a flow for unreachable steps, decisions with one exit, missing terminals and unlabelled edges.

Neither one can see the render, so both skills require a PNG render and an inspection of it before the diagram counts. `skills/arch-define-fitness-functions/references/arch-check.sh` is a working runner to copy into `scripts/arch-check.sh`.

## Sources

Ideas, structures and conventions adapted from:

- [arc42](https://arc42.org/) by Gernot Starke and Peter Hruschka, licensed CC BY-SA 4.0. Only the section structure of an architecture description is used as inspiration. None of its text is copied, and this repository stays under MIT.
- [The C4 model](https://c4model.com/) by Simon Brown, for the diagram levels.
- [MADR](https://adr.github.io/madr/), the Markdown decision record shape.
- [ATAM and the SEI architecture collection](https://www.sei.cmu.edu/library/architecture-tradeoff-analysis-method-collection/), for quality scenarios and trade-off points.
- [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html), for the six pillars as a checklist, not as an obligation.
- [Design Docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/) by Malte Ubl.
- [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design), for diagram kinds and file output.
- [cursor/plugins](https://github.com/cursor/plugins), `harness/pstack` by Lauren Tan, MIT: the architect, arena, blast radius and explanation patterns.
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) by Addy Osmani, MIT: interface design, doubt driven review, decision records, security and performance thinking.

## License

MIT for this repository. See `LICENSE`. The MIT texts of the sources that carry that licence are reproduced below.

### cursor/plugins (pstack)

MIT License

Copyright (c) 2026 Lauren Tan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

### addyosmani/agent-skills

MIT License

Copyright (c) 2025 Addy Osmani

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

### arc42

arc42 is licensed CC BY-SA 4.0. This repository uses its section structure as inspiration only. No arc42 text is copied or adapted, and no arc42 content is redistributed here.
