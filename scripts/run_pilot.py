"""Run the pilot: generate a test per (scenario, method, provider) and run it 3 times.

    python scripts/run_pilot.py --methods A,B,C --providers claude,codex,agy

Cells are executed in a random order fixed by --seed. Every cell writes
results/pilot/runs/<run_id>/ (generation log, test source, run results) and appends one
summary line to results/pilot/runs.jsonl. Finished cells are skipped, so the script can be
resumed. The planned design is pre-registered in data/pilot/protocol.json.
"""
import argparse
import datetime as dt
import json
from pathlib import Path
import random
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from uitestgen import agent, llm, runner  # noqa: E402
from uitestgen import planner as planner_v1  # noqa: E402
from uitestgen.device import Device  # noqa: E402
from uitestgen.emit_uiautomator import class_name_for, emit  # noqa: E402
from uitestgen.ir import TestIR  # noqa: E402
from uitestgen.planner import Scenario, generate  # noqa: E402
from uitestgen.planner2 import Scenario2, generate2  # noqa: E402

SCENARIOS = ROOT / "data" / "pilot" / "scenarios"
OUT = ROOT / "results" / "pilot"


def git_commit() -> str:
    head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "status", "--porcelain", "src", "harness", "scripts", "data/pilot"],
                           cwd=ROOT, capture_output=True, text=True).stdout.strip()
    return head + ("-dirty" if dirty else "")


def load_scenarios(names, directory=SCENARIOS):
    found = {}
    for path in sorted(directory.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        if "scenario" not in data:  # e.g. a hand-written IR stored next to the scenarios
            continue
        scenario = Scenario.from_dict(data)
        scenario.raw = data  # for IR v2 methods (checkpoints)
        found[data["scenario_id"]] = scenario
    return [found[n] for n in names] if names else list(found.values())


def run_cell(device: Device, scenario: Scenario, method: str, provider: str, run_id: str,
             repeats: int, agent_minutes: int, out_dir: Path) -> dict:
    cell_dir = out_dir / "runs" / run_id
    cell_dir.mkdir(parents=True, exist_ok=True)
    class_name = class_name_for(run_id)
    started = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    if method == "A":
        gen = agent.run(scenario, provider, class_name, cell_dir / "workspace", minutes=agent_minutes)
        source, gen_status = gen.test_source, gen.status
        gen_info = {"seconds": gen.seconds, "llm_calls": 1, "repairs": None,
                    "usage": [gen.call.get("usage", {})], "error": gen.call.get("error", "")}
        (cell_dir / "generation.json").write_text(json.dumps(gen.to_dict(), ensure_ascii=False, indent=1))
    elif method in ("B2", "C2", "C2s", "C2r"):
        # C2r: a fresh C2 generation run interleaved with C2s (iteration 3 control)
        gen = generate2(device, Scenario2.from_dict(scenario.raw), provider, "C2" if method == "C2r" else method)
        gen_status = gen.status
        source = emit(TestIR.from_dict(gen.ir), class_name) if gen.status == "completed" else None
        usage = [a.call.get("usage", {}) for s in gen.steps for a in s.attempts]
        gen_info = {"seconds": gen.seconds, "llm_calls": gen.llm_calls, "repairs": gen.repairs,
                    "usage": usage, "error": "", "rejected": gen.rejected}
        (cell_dir / "generation.json").write_text(json.dumps(gen.to_dict(), ensure_ascii=False, indent=1))
    else:
        gen = generate(device, scenario, provider, method)
        gen_status = gen.status
        source = emit(TestIR.from_dict(gen.ir), class_name) if gen.status == "completed" else None
        usage = [a.call.get("usage", {}) for s in gen.steps for a in s.attempts]
        gen_info = {"seconds": gen.seconds, "llm_calls": gen.llm_calls, "repairs": gen.repairs,
                    "usage": usage, "error": ""}
        (cell_dir / "generation.json").write_text(json.dumps(gen.to_dict(), ensure_ascii=False, indent=1))
    runs, build = [], None
    if source:
        (cell_dir / (class_name + ".kt")).write_text(source, encoding="utf-8")
        runner.install_test_source(source, class_name)
        build = runner.build()
        (cell_dir / "build.log").write_text(build.log_tail, encoding="utf-8")
        if build.ok:
            runner.install(device)
            runs = [r.to_dict() for r in runner.run_repeated(device, class_name, scenario.package, repeats)]
    summary = {
        "run_id": run_id, "scenario_id": scenario.scenario_id, "package": scenario.package,
        "method": method, "provider": provider, "model": llm.PROVIDERS[provider]["model"],
        "generation_status": gen_status, "generation": gen_info,
        "build_ok": bool(build and build.ok), "build_seconds": build.seconds if build else None,
        "runs": runs, "repeats_planned": repeats, "started_utc": started,
        "finished_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "code_commit": git_commit(),
        "screen_format": planner_v1.SCREEN_FORMAT if method in ("B", "C") else None,
    }
    (cell_dir / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1))
    with (out_dir / "runs.jsonl").open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(summary, ensure_ascii=False) + "\n")
    return summary


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--methods", default="A,B,C")
    parser.add_argument("--providers", default="claude,codex,agy")
    parser.add_argument("--scenarios", default="", help="comma-separated ids (default: all pilot scenarios)")
    parser.add_argument("--scenario-dir", type=Path, default=SCENARIOS)
    parser.add_argument("--generations", type=int, default=1)
    parser.add_argument("--repeats", type=int, default=3)
    parser.add_argument("--agent-minutes", type=int, default=20)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--serial", default=None)
    parser.add_argument("--out", type=Path, default=OUT)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--screen-format", type=int, default=1, choices=(1, 2),
                        help="screen description of the planner (1 = pre-registered, 2 = post-hoc fix)")
    args = parser.parse_args(argv)
    args.out = args.out.resolve()
    import uitestgen.planner as planner_module
    planner_module.SCREEN_FORMAT = args.screen_format

    scenarios = load_scenarios([s for s in args.scenarios.split(",") if s], args.scenario_dir)
    cells = [(sc, m, p, g) for sc in scenarios for m in args.methods.split(",")
             for p in args.providers.split(",") for g in range(1, args.generations + 1)]
    random.Random(args.seed).shuffle(cells)
    args.out.mkdir(parents=True, exist_ok=True)
    done = set()
    if (args.out / "runs.jsonl").exists():
        done = {json.loads(l)["run_id"] for l in (args.out / "runs.jsonl").read_text().splitlines() if l.strip()}
    device = Device(serial=args.serial)
    device.disable_animations()
    if any(m in ("B2", "C2", "C2s", "C2r") for m in args.methods.split(",")):
        # IR v2 methods snapshot all windows through the harness (DumpTest), so install it first.
        build = runner.build()
        if not build.ok:
            raise SystemExit("harness build failed:\n" + build.log_tail)
        runner.install(device)
        device.snapshot_mode = "instrumentation"
    for scenario, method, provider, g in cells:
        run_id = "{}__{}__{}__g{}".format(scenario.scenario_id, method, provider, g)
        if run_id in done:
            print("skip", run_id)
            continue
        print("run ", run_id, flush=True)
        if args.dry_run:
            continue
        summary = run_cell(device, scenario, method, provider, run_id, args.repeats,
                           args.agent_minutes, args.out)
        outcomes = [r["outcome"] for r in summary["runs"]]
        print("  ->", summary["generation_status"], "build" if summary["build_ok"] else "no-build",
              outcomes, round(summary["generation"]["seconds"], 1), "s", flush=True)


if __name__ == "__main__":
    main()
