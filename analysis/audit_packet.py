"""Build the audit packet: every generated test next to its scenario reference.

    python analysis/audit_packet.py [--runs results/pilot/runs.jsonl] [--out results/pilot/audit_packet.md]

The packet lists, for each generation, the scenario, its checkpoints and forbidden
simplifications, the generation status, the run outcomes and the test source. The
method and provider are replaced by a neutral label (G01, G02, ...) so that the auditor
judges the test, not its origin; the key is written to a separate file. Tests of methods
B and C are recognisable by their generated header and helper calls, so the audit is
not fully blind; this is reported as a threat to validity.
"""
import argparse
import json
from pathlib import Path
import random
import re

ROOT = Path(__file__).resolve().parents[1]
SCENARIOS = ROOT / "data" / "pilot" / "scenarios"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--runs", type=Path, default=ROOT / "results" / "pilot" / "runs.jsonl")
    parser.add_argument("--out", type=Path, default=ROOT / "results" / "pilot" / "audit_packet.md")
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--scenario-dir", type=Path, default=SCENARIOS)
    parser.add_argument("--blind", action="store_true",
                        help="neutral class name, no generator header comment, no generation status or run outcomes")
    args = parser.parse_args(argv)
    runs = [json.loads(l) for l in args.runs.read_text(encoding="utf-8").splitlines() if l.strip()]
    random.Random(args.seed).shuffle(runs)
    scenarios = {json.loads(p.read_text())["scenario_id"]: json.loads(p.read_text())
                 for p in args.scenario_dir.glob("*.json") if "scenario" in json.loads(p.read_text())}
    lines = ["# Audit packet", "",
             "For every generation decide: for each checkpoint, is it asserted on the intended element "
             "and screen (yes/no)? Is any forbidden simplification present? Are there taps by "
             "coordinates, fixed sleeps, weakened or dropped assertions? Verdict ok only if all "
             "checkpoints are asserted correctly and nothing forbidden is present.", ""]
    key = {}
    for i, run in enumerate(runs, 1):
        label = "G{:02d}".format(i)
        key[label] = run.get("_key", run["run_id"])
        sc = scenarios[run["scenario_id"]]
        # "_cell" lets one packet combine several result directories (see analysis/iter2_audit.py)
        cell = Path(run["_cell"]) if "_cell" in run else args.runs.resolve().parent / "runs" / run["run_id"]
        sources = sorted(cell.glob("*.kt"))
        lines += ["## {} — scenario {}".format(label, sc["scenario_id"]), "",
                  "Scenario: " + sc["scenario"], "", "Checkpoints:"]
        lines += ["- {}: {} (screen: {}; evidence: {})".format(c["id"], c["expected"], c["screen"], c["evidence"])
                  for c in sc["checkpoints"]]
        lines += ["", "Forbidden: " + "; ".join(sc["forbidden"]), ""]
        if not args.blind:
            lines += ["Generation status: {}; build ok: {}; runs: {}".format(
                run["generation_status"], run["build_ok"], [r["outcome"] for r in run["runs"]]), ""]
        if sources:
            code = sources[0].read_text(encoding="utf-8").rstrip()
            if args.blind:
                code = re.sub(r"\bclass\s+\w+", "class GeneratedTest", code)
                code = re.sub(r"/\*\* Generated from Test IR.*?\*/\n", "", code)
            lines += ["```kotlin", code, "```", ""]
        else:
            lines += ["(no test produced)", ""]
    args.out.write_text("\n".join(lines), encoding="utf-8")
    args.out.with_name("audit_key.json").write_text(json.dumps(key, indent=1))
    print("written", args.out, len(runs), "generations")


if __name__ == "__main__":
    main()
