"""Blind audit of the repaired tests of iteration 3, experiment R (protocol 3).

    python analysis/iter3_audit.py packet   # -> results/iter3/R/audit/audit_packet.md + audit_key.json
    python analysis/iter3_audit.py merge results/iter3/R/audit/astra_blind.csv   # -> results/iter3/R/audit.csv

The packet mixes the tests repaired from Test IR (R-det/R-LLM, results/iter3/R/ir) and the tests
repaired by coding agents (R-K, results/iter3/R/agent); class names are neutral, run outcomes hidden.
"""
import csv
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))
import audit_packet  # noqa: E402

R = ROOT / "results" / "iter3" / "R"
AUDIT = R / "audit"
AUDITOR = "gpt-6.3-astra (high), blind packet, protocol 3 (R)"


def load(path):
    return [json.loads(l) for l in path.read_text().splitlines() if l.strip()]


def packet():
    AUDIT.mkdir(parents=True, exist_ok=True)
    rows = []
    for kind, log in (("ir", "repair_ir.jsonl"), ("agent", "repair_agent.jsonl")):
        for e in load(R / log):
            if e.get("status") not in ("repaired", "unchanged", "completed"):
                continue
            rows.append({"run_id": e["run_id"], "scenario_id": e["scenario_id"], "generation_status": "completed",
                         "build_ok": True, "runs": [], "_cell": str(R / kind / e["run_id"]),
                         "_key": kind + "/" + e["run_id"]})
    combined = AUDIT / "combined_runs.jsonl"
    combined.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    audit_packet.main(["--runs", str(combined), "--out", str(AUDIT / "audit_packet.md"), "--blind",
                       "--scenario-dir", str(ROOT / "data" / "iter2" / "scenarios"), "--seed", "17"])


def merge(path):
    key = json.loads((AUDIT / "audit_key.json").read_text())
    with open(path, encoding="utf-8") as stream:
        verdicts = list(csv.DictReader(stream))
    assert sorted(v["label"] for v in verdicts) == sorted(key)
    rows = []
    for v in verdicts:
        kind, run_id = key[v["label"]].split("/", 1)
        rows.append(dict({"kind": kind, "run_id": run_id}, **v, auditor=AUDITOR))
    rows.sort(key=lambda r: (r["kind"], r["run_id"]))
    with (R / "audit.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print("written", R / "audit.csv", len(rows))


if __name__ == "__main__":
    packet() if sys.argv[1] == "packet" else merge(sys.argv[2])
