"""Metrics of the pilot from results/pilot/runs.jsonl (and the audit, if present).

    python analysis/pilot_metrics.py [--runs results/pilot/runs.jsonl] [--audit results/pilot/audit.csv]

Definitions (data/pilot/protocol.json):
* SPR  = successful runs / planned runs (3 per generation). A generation that is not
         completed, or whose test does not build, contributes 3 failed planned runs.
         SPR_raw counts JUnit passes; SPR_audited additionally requires the audit verdict
         "all checkpoints asserted on the intended element, no forbidden simplification".
* CVR  = generations with a compiling test / all generations.
* Cost = wall time and tokens per generation (counted once, not per run); output tokens include
         reasoning/thinking tokens, which the CLIs already count inside output_tokens (fixed
         16.12.2026: they were added a second time for codex and agy); LLM calls and
         repair iterations for B/C.
Repeated runs of one test are not independent observations; values are reported per
scenario and pooled per method/provider descriptively (no significance test).
Only the standard library is used.
"""
import argparse
import csv
import json
from pathlib import Path
from statistics import median
from typing import Dict, List

ROOT = Path(__file__).resolve().parents[1]


def tokens(provider: str, usage_list: List[dict]) -> Dict[str, int]:
    """Normalised token counts summed over the calls of one generation."""
    total = {"input": 0, "cached": 0, "output": 0}
    for entry in usage_list:
        if not entry:
            continue
        if provider == "claude":
            models = entry.get("modelUsage") or {}
            for m in models.values():
                total["input"] += m.get("inputTokens", 0) + m.get("cacheReadInputTokens", 0) \
                    + m.get("cacheCreationInputTokens", 0)
                total["cached"] += m.get("cacheReadInputTokens", 0)
                total["output"] += m.get("outputTokens", 0)
        elif provider == "codex":
            u = entry.get("usage") or {}
            total["input"] += u.get("input_tokens", 0)
            total["cached"] += u.get("cached_input_tokens", 0)
            total["output"] += u.get("output_tokens", 0)  # reasoning_output_tokens is part of it
        elif provider == "agy":
            u = entry.get("usage") or {}
            total["input"] += u.get("input_tokens", 0) + u.get("cache_read_tokens", 0)
            total["cached"] += u.get("cache_read_tokens", 0)
            total["output"] += u.get("output_tokens", 0)  # thinking_tokens is part of it (total = input + output)
    return total


def load_audit(path: Path) -> Dict[str, dict]:
    if not path.exists():
        return {}
    with path.open(encoding="utf-8") as stream:
        return {row["run_id"]: row for row in csv.DictReader(stream)}


def per_generation(runs: List[dict], audit: Dict[str, dict]) -> List[dict]:
    rows = []
    for r in runs:
        planned = r.get("repeats_planned", 3)
        passes = sum(1 for x in r["runs"] if x["outcome"] == "pass")
        completed = r["generation_status"] == "completed"
        a = audit.get(r["run_id"])
        audit_ok = None if a is None else a.get("verdict", "").strip().lower() == "ok"
        tok = tokens(r["provider"], r["generation"].get("usage", []))
        rows.append({
            "run_id": r["run_id"], "scenario": r["scenario_id"], "method": r["method"],
            "provider": r["provider"], "generation_status": r["generation_status"],
            "build_ok": r["build_ok"], "passes": passes if (completed or r["method"] == "A") and r["build_ok"] else 0,
            "planned": planned, "audit_ok": audit_ok,
            "passes_audited": (passes if audit_ok else 0) if audit_ok is not None else None,
            "gen_seconds": round(r["generation"]["seconds"], 1),
            "llm_calls": r["generation"].get("llm_calls"), "repairs": r["generation"].get("repairs"),
            "tokens_input": tok["input"], "tokens_cached": tok["cached"], "tokens_output": tok["output"],
            "outcomes": " ".join(x["outcome"] for x in r["runs"]),
        })
    return rows


def aggregate(rows: List[dict], keys) -> List[dict]:
    groups: Dict[tuple, List[dict]] = {}
    for row in rows:
        groups.setdefault(tuple(row[k] for k in keys), []).append(row)
    out = []
    for key, items in sorted(groups.items()):
        planned = sum(i["planned"] for i in items)
        audited = [i for i in items if i["passes_audited"] is not None]
        out.append({
            **dict(zip(keys, key)),
            "generations": len(items),
            "spr_raw_pct": round(100.0 * sum(i["passes"] for i in items) / planned, 1),
            "spr_audited_pct": (round(100.0 * sum(i["passes_audited"] for i in audited)
                                      / sum(i["planned"] for i in audited), 1) if audited else ""),
            "cvr_pct": round(100.0 * sum(1 for i in items if i["build_ok"]) / len(items), 1),
            "median_gen_seconds": round(median(i["gen_seconds"] for i in items), 1),
            "median_tokens_input": int(median(i["tokens_input"] for i in items)),
            "median_tokens_output": int(median(i["tokens_output"] for i in items)),
        })
    return out


def write_csv(path: Path, rows: List[dict]) -> None:
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--runs", type=Path, default=ROOT / "results" / "pilot" / "runs.jsonl")
    parser.add_argument("--audit", type=Path, default=ROOT / "results" / "pilot" / "audit.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "results" / "pilot" / "analysis")
    args = parser.parse_args(argv)
    runs = [json.loads(l) for l in args.runs.read_text(encoding="utf-8").splitlines() if l.strip()]
    rows = per_generation(runs, load_audit(args.audit))
    args.output.mkdir(parents=True, exist_ok=True)
    write_csv(args.output / "per_generation.csv", rows)
    for keys, name in ((("method",), "by_method"), (("method", "provider"), "by_method_provider"),
                       (("scenario", "method"), "by_scenario_method")):
        table = aggregate(rows, keys)
        write_csv(args.output / (name + ".csv"), table)
        print("\n" + name)
        for row in table:
            print("  ", row)


if __name__ == "__main__":
    main()
