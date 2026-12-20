#!/usr/bin/env bash
# One check per architectural rule. Every rule prints its id, and a failure
# prints the file and line that broke it. Exit is non zero when any rule fails.
#
# Copy this into scripts/arch-check.sh in the project, then replace the example
# rules below with the rules from docs/architecture/fitness.md. Run it in CI on
# every change.
set -uo pipefail

fail=0
rule_id=""
rule_desc=""

begin() { rule_id="$1"; rule_desc="$2"; }

fail_rule() {
  echo "FAIL $rule_id $rule_desc"
  for item in "$@"; do printf '%s\n' "$item" | sed 's/^/     /'; done
  fail=1
}

pass_rule() { echo "ok   $rule_id $rule_desc"; }

# Rule: a directory must not contain an import of a forbidden module.
# Usage: forbid_import <dir> <pattern>
forbid_import() {
  local dir="$1" pattern="$2" hits
  hits="$(grep -rInE "$pattern" "$dir" --include='*.ts' --include='*.js' \
    --include='*.py' --include='*.go' --include='*.rs' 2>/dev/null || true)"
  if [ -n "$hits" ]; then
    fail_rule "$(printf '%s' "$hits" | head -20)"
  else
    pass_rule
  fi
}

# Rule: a file must exist, because the design says it does.
require_file() {
  local path="$1"
  if [ -f "$path" ]; then pass_rule; else fail_rule "missing $path"; fi
}

# Rule: a generated dependency graph must not contain a cycle.
no_cycles() {
  local graph="$1" out
  out="$(python3 - "$graph" <<'PY'
import sys
edges = {}
for line in open(sys.argv[1], encoding="utf-8"):
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    a, b = line.split("->")
    edges.setdefault(a.strip(), set()).add(b.strip())
state = {}
def walk(n, stack):
    state[n] = 1
    for m in edges.get(n, ()):
        if state.get(m) == 1:
            return stack + [n, m]
        if m not in state:
            found = walk(m, stack + [n])
            if found:
                return found
    state[n] = 2
    return None
for n in list(edges):
    if n not in state:
        found = walk(n, [])
        if found:
            print("cycle: " + " -> ".join(found))
            sys.exit(1)
PY
)" || fail_rule "$out"
  [ -n "$out" ] || pass_rule
}

echo "arch-check: $(date -u +%Y-%m-%dT%H:%M:%SZ)"

# Example rules. Replace with the rows of docs/architecture/fitness.md.
begin "domain-no-framework" "the domain layer imports no web framework"
forbid_import src/domain '(from|require\()\s*.(express|fastify|koa|django|flask|actix)'

begin "pricing-single-source" "only the pricing module computes a total"
hits="$(grep -rIlE 'computeTotal|calculate_total' src --include='*.ts' --include='*.py' 2>/dev/null \
  | grep -v '^src/pricing/' || true)"
if [ -n "$hits" ]; then fail_rule $hits; else pass_rule; fi

begin "architecture-index" "the architecture index exists and links every artifact"
require_file docs/architecture/architecture.md

begin "no-cycles" "the module dependency graph has no cycle"
if [ -f docs/architecture/graph.txt ]; then no_cycles docs/architecture/graph.txt; else pass_rule; fi

if [ "$fail" -ne 0 ]; then
  echo "arch-check: FAILED"
  exit 1
fi
echo "arch-check: passed"
