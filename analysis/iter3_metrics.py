"""Metrics of iteration 3 (protocol 3, data/iter3/protocol.json).

    python analysis/iter3_metrics.py

S: C2s vs C2r (and A of iteration 2 as reference) from results/iter3/S, the blind audit
results/iter3/S/audit.csv and fault detection (results/fault_detection/fd.jsonl, source
results/iter3/S); the pre-registered criteria HS1-HS3 are evaluated.
R: trigger check, repairs and verification from results/iter3/R. Output: results/iter3/analysis/.
"""
import json
from pathlib import Path
from statistics import median
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))
from pilot_metrics import load_audit, per_generation, tokens, write_csv  # noqa: E402

A_UNCACHED_MEDIAN = 24007  # iteration 2, results/iter2/analysis/by_method.csv


def load(path: Path):
    return [json.loads(l) for l in path.read_text().splitlines() if l.strip()] if path.exists() else []


def strict(e):
    return bool(e and e.get("eligible") and all(
        r["outcome"] != "pass" and r["message"].startswith("java.lang.AssertionError") for r in e["defect_runs"]))


def s_part(out: Path):
    runs = load(ROOT / "results" / "iter3" / "S" / "runs.jsonl")
    if not runs:
        return {}
    rows = per_generation(runs, load_audit(ROOT / "results" / "iter3" / "S" / "audit.csv"))
    fd = {e["run_id"]: e for e in load(ROOT / "results" / "fault_detection" / "fd.jsonl")
          if e["source"] == "results/iter3/S"}
    for row, run in zip(rows, runs):
        e = fd.get(run["run_id"])
        row["tokens_uncached"] = row["tokens_input"] - row["tokens_cached"]
        row["fd_detected"] = bool(e and e.get("detected"))
        row["fd_detected_assertion"] = strict(e)
        row["good"] = bool(row["audit_ok"]) and row["passes"] == row["planned"] and row["fd_detected_assertion"]
    write_csv(out / "S_per_generation.csv", rows)
    summary = []
    for keys in (("method",), ("method", "provider")):
        groups = {}
        for r in rows:
            groups.setdefault(tuple(r[k] for k in keys), []).append(r)
        for key, items in sorted(groups.items()):
            summary.append({
                **dict(zip(keys, key)), **({"provider": "all"} if keys == ("method",) else {}),
                "generations": len(items),
                "tests": sum(1 for i in items if i["build_ok"]),
                "spr_raw_pct": round(100.0 * sum(i["passes"] for i in items) / sum(i["planned"] for i in items), 1),
                "audit_ok": sum(1 for i in items if i["audit_ok"]),
                "fd_detected_assertion": sum(1 for i in items if i["fd_detected_assertion"]),
                "good": sum(1 for i in items if i["good"]),
                "median_seconds": round(median(i["gen_seconds"] for i in items), 1),
                "median_llm_calls": median(i["llm_calls"] for i in items),
                "median_uncached": int(median(i["tokens_uncached"] for i in items)),
                "median_input": int(median(i["tokens_input"] for i in items)),
                "median_output": int(median(i["tokens_output"] for i in items)),
            })
    write_csv(out / "S_summary.csv", summary)
    # paired per cell
    cells = {}
    for r in rows:
        cells.setdefault((r["scenario"], r["provider"]), {})[r["method"]] = r
    paired = [{"scenario": s, "provider": p, "uncached_C2s": c["C2s"]["tokens_uncached"], "uncached_C2r": c["C2r"]["tokens_uncached"],
               "ratio": round(c["C2s"]["tokens_uncached"] / max(1, c["C2r"]["tokens_uncached"]), 2),
               "good_C2s": c["C2s"]["good"], "good_C2r": c["C2r"]["good"]}
              for (s, p), c in sorted(cells.items()) if "C2s" in c and "C2r" in c]
    write_csv(out / "S_paired.csv", paired)
    by = {s["method"]: s for s in summary if s["provider"] == "all"}
    crit = {}
    if "C2s" in by and "C2r" in by:
        crit = {
            "HS1_uncached_C2s_le_half_C2r": by["C2s"]["median_uncached"] <= 0.5 * by["C2r"]["median_uncached"],
            "HS2_uncached_C2s_le_A": by["C2s"]["median_uncached"] <= A_UNCACHED_MEDIAN,
            "HS3_good_C2s_ge_C2r_minus_1": by["C2s"]["good"] >= by["C2r"]["good"] - 1,
            "values": {"C2s_uncached": by["C2s"]["median_uncached"], "C2r_uncached": by["C2r"]["median_uncached"],
                       "A_uncached": A_UNCACHED_MEDIAN, "C2s_good": by["C2s"]["good"], "C2r_good": by["C2r"]["good"]},
        }
    return {"summary": summary, "criteria": crit}


def r_part(out: Path):
    base = ROOT / "results" / "iter3" / "R"
    trig = load(base / "trigger.jsonl")
    rir = load(base / "repair_ir.jsonl")
    rag = load(base / "repair_agent.jsonl")
    ver = {(e["kind"], e["run_id"]): e for e in load(base / "verify.jsonl")}
    res = {}
    if trig:
        res["trigger"] = {m: {"tests": sum(1 for t in trig if t["method"] == m),
                              "passes_3": sum(1 for t in trig if t["method"] == m and t["passes"] == 3),
                              "passes_1_2": sum(1 for t in trig if t["method"] == m and 0 < t["passes"] < 3),
                              "passes_0": sum(1 for t in trig if t["method"] == m and t["passes"] == 0)}
                          for m in ("A", "C2")}
    if rir:
        rows = []
        for e in rir:
            v = ver.get(("ir", e["run_id"]), {})
            calls = e.get("llm_calls", 0)
            tok = tokens(e["provider"], e.get("usage", []))
            rows.append({"run_id": e["run_id"], "scenario": e["scenario_id"], "provider": e["provider"],
                         "status": e["status"], "triggered": " ".join(t for t in e.get("triggered", [])),
                         "methods": " ".join(m or "" for m in e.get("methods", [])), "llm_calls": calls,
                         "tokens_uncached": tok["input"] - tok["cached"], "tokens_output": tok["output"],
                         "seconds": e.get("seconds"), "invariants_kept": e.get("invariants_kept"),
                         "changed_passes": v.get("changed_passes"), "detected_by_assertion": v.get("detected_by_assertion"),
                         "success": v.get("success")})
        write_csv(out / "R_ir.csv", rows)
        res["repair_ir"] = {"tests": len(rows), "repaired_or_unchanged": sum(r["status"] in ("repaired", "unchanged") for r in rows),
                            "without_model": sum(1 for r in rows if r["status"] in ("repaired", "unchanged") and r["llm_calls"] == 0),
                            "success": sum(1 for r in rows if r["success"]),
                            "median_llm_calls": median(r["llm_calls"] for r in rows)}
    if rag:
        rows = []
        for e in rag:
            v = ver.get(("agent", e["run_id"]), {})
            tok = tokens(e["provider"], e.get("usage", []))
            rows.append({"run_id": e["run_id"], "provider": e["provider"], "status": e["status"],
                         "seconds": e.get("seconds"), "tokens_uncached": tok["input"] - tok["cached"],
                         "tokens_output": tok["output"], "changed_passes": v.get("changed_passes"),
                         "detected_by_assertion": v.get("detected_by_assertion"), "success": v.get("success")})
        write_csv(out / "R_agent.csv", rows)
        res["repair_agent"] = {"sessions": len([r for r in rows if r["status"] != "not_broken"]),
                               "success": sum(1 for r in rows if r["success"])}
    return res


def main():
    out = ROOT / "results" / "iter3" / "analysis"
    out.mkdir(parents=True, exist_ok=True)
    result = {"S": s_part(out), "R": r_part(out)}
    (out / "summary.json").write_text(json.dumps(result, ensure_ascii=False, indent=1))
    print(json.dumps(result, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
