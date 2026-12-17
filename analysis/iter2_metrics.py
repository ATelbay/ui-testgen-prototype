"""Metrics of iteration 2 (protocol 2, data/iter2/protocol.json).

    python analysis/iter2_metrics.py

Pools the generations of the four methods of protocol 2:
* A  — coding agents: results/pilot (pilot scenarios) + results/iter2 (held-out scenarios);
* C1 — iteration-1 planner, screen format 2: results/pilot_v2 (pilot) + results/iter2 method C (held-out);
* B2, C2 — iteration-2 planner without / with screen-based checks: results/iter2 (all six scenarios).
Audit verdicts come from the audit.csv next to each runs.jsonl, fault detection from
results/fault_detection/fd.jsonl. Tables are written to results/iter2/analysis/.
"""
import csv
import json
from pathlib import Path
from statistics import median
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))
from pilot_metrics import load_audit, per_generation, write_csv  # noqa: E402

PROTOCOL = json.loads((ROOT / "data" / "iter2" / "protocol.json").read_text())
HELD_OUT = set(PROTOCOL["scenarios"]["held_out"])
PILOT = set(PROTOCOL["scenarios"]["pilot"])
SOURCES = [  # (result dir, which runs, method label in iteration 2)
    ("results/pilot", lambda r: r["method"] == "A" and r["scenario_id"] in PILOT, "A"),
    ("results/pilot_v2", lambda r: r["method"] == "C" and r["scenario_id"] in PILOT, "C1"),
    ("results/iter2", lambda r: r["method"] == "A" and r["scenario_id"] in HELD_OUT, "A"),
    ("results/iter2", lambda r: r["method"] == "C" and r["scenario_id"] in HELD_OUT, "C1"),
    ("results/iter2", lambda r: r["method"] in ("B2", "C2"), None),
]
ORDER = {"A": 0, "C1": 1, "B2": 2, "C2": 3}


def load_rows():
    fd = {}
    fd_path = ROOT / "results" / "fault_detection" / "fd.jsonl"
    if fd_path.exists():
        for line in fd_path.read_text().splitlines():
            e = json.loads(line)
            fd[(e["source"], e["run_id"])] = e
    rows = []
    for source, keep, label in SOURCES:
        runs_path = ROOT / source / "runs.jsonl"
        if not runs_path.exists():
            continue
        runs = [r for r in map(json.loads, runs_path.read_text().splitlines()) if keep(r)]
        # C1 on the pilot scenarios: blind protocol-2 audit (results/pilot_v2/audit_blind.csv)
        audit = load_audit(ROOT / source / ("audit_blind.csv" if source == "results/pilot_v2" else "audit.csv"))
        for row, run in zip(per_generation(runs, audit), runs):
            row["method"] = label or run["method"]
            row["set"] = "held_out" if run["scenario_id"] in HELD_OUT else "pilot"
            row["source"] = source
            e = fd.get((source, run["run_id"]))
            row["fd_eligible"] = bool(e and e.get("eligible"))
            row["fd_detected"] = bool(e and e.get("detected"))
            row["fd_outcomes"] = " ".join(e.get("defect_outcomes", [])) if e else ""
            row["tokens_uncached"] = row["tokens_input"] - row["tokens_cached"]
            rows.append(row)
    return rows


def summarise(rows, keys):
    groups = {}
    for row in rows:
        groups.setdefault(tuple(row[k] for k in keys), []).append(row)
    out = []
    for key, items in sorted(groups.items(), key=lambda kv: [ORDER.get(k, k) for k in kv[0]]):
        planned = sum(i["planned"] for i in items)
        audited = [i for i in items if i["audit_ok"] is not None]
        eligible = [i for i in items if i["fd_eligible"]]
        stable = [i for i in eligible if i["passes"] == i["planned"]]
        out.append({
            **dict(zip(keys, key)),
            "generations": len(items),
            "spr_raw_pct": round(100.0 * sum(i["passes"] for i in items) / planned, 1),
            "audit_ok": "{}/{}".format(sum(1 for i in audited if i["audit_ok"]), len(audited)),
            "spr_audited_pct": (round(100.0 * sum(i["passes_audited"] for i in audited)
                                      / sum(i["planned"] for i in audited), 1) if audited else ""),
            "fd_detected": "{}/{}".format(sum(i["fd_detected"] for i in eligible), len(eligible)),
            "fd_detected_stable": "{}/{}".format(sum(i["fd_detected"] for i in stable), len(stable)),
            "median_gen_seconds": round(median(i["gen_seconds"] for i in items), 1),
            "median_tokens_output": int(median(i["tokens_output"] for i in items)),
            "median_tokens_uncached": int(median(i["tokens_uncached"] for i in items)),
            "median_tokens_input": int(median(i["tokens_input"] for i in items)),
        })
    return out


def main():
    rows = load_rows()
    out = ROOT / "results" / "iter2" / "analysis"
    out.mkdir(parents=True, exist_ok=True)
    rows.sort(key=lambda r: (r["set"], r["scenario"], ORDER[r["method"]], r["provider"]))
    write_csv(out / "per_generation.csv", rows)
    for keys, name in ((("method",), "by_method"), (("set", "method"), "by_set_method"),
                       (("method", "provider"), "by_method_provider"),
                       (("scenario", "method"), "by_scenario_method")):
        table = summarise(rows, keys)
        write_csv(out / (name + ".csv"), table)
        print("\n" + name)
        for row in table:
            print("  ", row)


if __name__ == "__main__":
    main()
