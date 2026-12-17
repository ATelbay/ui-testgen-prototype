"""Blind audit of iteration 2 (protocol 2): build the packet and merge the auditor's verdicts.

    python analysis/iter2_audit.py packet   # -> results/iter2/audit/audit_packet.md + audit_key.json
    python analysis/iter2_audit.py merge results/iter2/audit/astra_blind.csv

The packet holds every generation of results/iter2 and the C1 tests of the pilot scenarios
(results/pilot_v2, method C), which were judged only by the author before. Class names are
neutral, the generator header and run outcomes are removed (analysis/audit_packet.py --blind).
The merge step maps the auditor's labels back to run ids and writes results/iter2/audit.csv and
results/pilot_v2/audit_blind.csv (the C1 rows), which analysis/iter2_metrics.py reads.
"""
import csv
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))
import audit_packet  # noqa: E402

AUDIT = ROOT / "results" / "iter2" / "audit"
PILOT = {"jetchat_send", "jetchat_profile", "reply_search"}
AUDITOR = "gpt-6.3-astra (high), blind packet, protocol 2"


def packet():
    AUDIT.mkdir(parents=True, exist_ok=True)
    rows = []
    for line in (ROOT / "results" / "iter2" / "runs.jsonl").read_text().splitlines():
        run = json.loads(line)
        run["_cell"] = str(ROOT / "results" / "iter2" / "runs" / run["run_id"])
        run["_key"] = "iter2/" + run["run_id"]
        rows.append(run)
    for line in (ROOT / "results" / "pilot_v2" / "runs.jsonl").read_text().splitlines():
        run = json.loads(line)
        if run["method"] == "C" and run["scenario_id"] in PILOT:
            run["_cell"] = str(ROOT / "results" / "pilot_v2" / "runs" / run["run_id"])
            run["_key"] = "pilot_v2/" + run["run_id"]
            rows.append(run)
    combined = AUDIT / "combined_runs.jsonl"
    combined.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    audit_packet.main(["--runs", str(combined), "--out", str(AUDIT / "audit_packet.md"), "--blind",
                       "--scenario-dir", str(ROOT / "data" / "iter2" / "scenarios"), "--seed", "11"])


def merge(path: Path):
    key = json.loads((AUDIT / "audit_key.json").read_text())
    with path.open(encoding="utf-8") as stream:
        verdicts = list(csv.DictReader(stream))
    assert sorted(v["label"] for v in verdicts) == sorted(key), "labels do not match the key"
    out = {"iter2": [], "pilot_v2": []}
    for v in verdicts:
        source, run_id = key[v["label"]].split("/", 1)
        out[source].append(dict({"run_id": run_id}, **v, auditor=AUDITOR))
    for source, target in (("iter2", ROOT / "results" / "iter2" / "audit.csv"),
                           ("pilot_v2", ROOT / "results" / "pilot_v2" / "audit_blind.csv")):
        rows = sorted(out[source], key=lambda r: r["run_id"])
        with target.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)
        print("written", target, len(rows))


if __name__ == "__main__":
    if sys.argv[1] == "packet":
        packet()
    else:
        merge(Path(sys.argv[2]))
