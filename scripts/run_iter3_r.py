"""Iteration 3, experiment R (protocol 3): UI change -> trigger check -> repair -> verification.

    python scripts/run_iter3_r.py trigger        # stable A and C2 tests of iteration 2 on the UI-change builds
    python scripts/run_iter3_r.py repair_ir      # R-det / R-LLM on all stable C2 tests (IR replay)
    python scripts/run_iter3_r.py repair_agent   # R-K on the paired core (coding agent repairs the C2 Kotlin)
    python scripts/run_iter3_r.py verify         # repaired tests on the UI-change and UI-change+defect builds

Results go to results/iter3/R/ (one jsonl per stage; finished items are skipped on a re-run).
"""
import argparse
import json
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from uitestgen import agent, llm, repair, runner  # noqa: E402
from uitestgen.device import Device  # noqa: E402
from uitestgen.emit_uiautomator import class_name_for, emit  # noqa: E402
from uitestgen.ir import TestIR  # noqa: E402
from uitestgen.planner import Scenario  # noqa: E402

CORPUS = ROOT.parent / "corpus"
APPS = {"com.example.compose.jetchat": "Jetchat", "com.example.reply": "Reply"}
CLEAN = {"Jetchat": CORPUS / "compose-samples/Jetchat/app/build/outputs/apk/debug/app-debug.apk",
         "Reply": CORPUS / "compose-samples/Reply/app/build/outputs/apk/debug/app-debug.apk"}
CHANGED = {app: CORPUS / "ui_change" / (app + ".apk") for app in ("Jetchat", "Reply")}
OUT = ROOT / "results" / "iter3" / "R"
PAIRED = {"jetchat_send", "jetchat_info", "reply_open_back"}
SCENARIOS = ROOT / "data" / "iter2" / "scenarios"


def load_jsonl(path: Path):
    return [json.loads(l) for l in path.read_text().splitlines() if l.strip()] if path.exists() else []


def append(path: Path, entry: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(entry, ensure_ascii=False) + "\n")


def stable_tests():
    """Tests of iteration 2 (A, C2) that passed 3/3 on the original build."""
    tests = []
    for source, keep in (("results/pilot", lambda r: r["method"] == "A"),
                         ("results/iter2", lambda r: r["method"] in ("A", "C2"))):
        for r in load_jsonl(ROOT / source / "runs.jsonl"):
            if not keep(r) or sum(x["outcome"] == "pass" for x in r["runs"]) != 3:
                continue
            if source == "results/pilot" and r["scenario_id"] not in ("jetchat_send", "jetchat_profile", "reply_search"):
                continue
            if source == "results/iter2" and r["method"] == "A" and r["scenario_id"] in ("jetchat_send", "jetchat_profile", "reply_search"):
                continue
            cls = class_name_for(r["run_id"])
            tests.append({"source": source, "run_id": r["run_id"], "method": r["method"], "provider": r["provider"],
                          "scenario_id": r["scenario_id"], "package": r["package"], "class": cls,
                          "kt": ROOT / source / "runs" / r["run_id"] / (cls + ".kt")})
    return tests


def build_and_install(device, sources):
    """One harness build with all given (class, source) pairs; returns the classes that build."""
    for i, (cls, src) in enumerate(sources):
        runner.install_test_source(src, cls, clean=(i == 0))
    build = runner.build()
    if not build.ok:
        raise SystemExit("harness build failed:\n" + build.log_tail[-2000:])
    runner.install(device)


def install_app(device, apk: Path) -> None:
    device.run("install", "-r", str(apk), timeout=180)


def first_failure(runs):
    for r in runs:
        if r["outcome"] != "pass":
            return r["message"][:1500]
    return ""


def cmd_trigger(device, args):
    log = OUT / "trigger.jsonl"
    done = {e["run_id"] for e in load_jsonl(log)}
    tests = [t for t in stable_tests() if t["run_id"] not in done]
    if not tests:
        return
    build_and_install(device, [(t["class"], t["kt"].read_text(encoding="utf-8")) for t in tests])
    for package, app in APPS.items():
        install_app(device, CHANGED[app])
        for t in [t for t in tests if t["package"] == package]:
            runs = [r.to_dict() for r in runner.run_repeated(device, t["class"], package, 3)]
            passes = sum(r["outcome"] == "pass" for r in runs)
            entry = {k: v for k, v in t.items() if k != "kt"}
            entry.update(runs=runs, passes=passes, broken=passes < 3, failure=first_failure(runs))
            append(log, entry)
            print("trigger", t["run_id"], passes, flush=True)
        install_app(device, CLEAN[app])


def cmd_repair_ir(device, args):
    log = OUT / "repair_ir.jsonl"
    done = {e["run_id"] for e in load_jsonl(log)}
    tests = [t for t in stable_tests() if t["method"] == "C2" and t["run_id"] not in done]
    device.snapshot_mode = "instrumentation"
    build = runner.build()  # harness with DumpTest (generated tests of the last build are kept)
    if not build.ok:
        raise SystemExit(build.log_tail)
    runner.install(device)
    for package, app in APPS.items():
        group = [t for t in tests if t["package"] == package]
        if not group:
            continue
        olds = {}
        install_app(device, CLEAN[app])
        for t in group:
            ir = TestIR.from_dict(json.loads((ROOT / t["source"] / "runs" / t["run_id"] / "generation.json").read_text())["ir"])
            try:
                olds[t["run_id"]] = (ir, repair.capture(device, ir))
            except Exception as exc:  # noqa: BLE001 - recorded
                append(log, dict({k: v for k, v in t.items() if k != "kt"}, status="replay_error", error=str(exc)))
        install_app(device, CHANGED[app])
        for t in group:
            if t["run_id"] not in olds:
                continue
            ir, snaps = olds[t["run_id"]]
            result = repair.repair(device, ir, snaps, t["provider"], use_llm=True)
            new_ir = TestIR.from_dict(result.ir)
            cell = OUT / "ir" / t["run_id"]
            cell.mkdir(parents=True, exist_ok=True)
            (cell / "repair.json").write_text(json.dumps(result.to_dict(), ensure_ascii=False, indent=1))
            cls = t["class"] + "_R"
            (cell / (cls + ".kt")).write_text(emit(new_ir, cls), encoding="utf-8")
            entry = {k: v for k, v in t.items() if k != "kt"}
            steps = result.steps
            entry.update(status=result.status, seconds=round(result.seconds, 1), llm_calls=result.llm_calls,
                         triggered=[s.trigger for s in steps if s.trigger],
                         methods=[s.method for s in steps if s.trigger],
                         invariants_kept=repair.invariants_kept(ir, new_ir), repaired_class=cls,
                         usage=[u for s in steps for u in s.usage])
            append(log, entry)
            print("repair_ir", t["run_id"], result.status, entry["methods"], result.llm_calls, flush=True)
        install_app(device, CLEAN[app])


REPAIR_TASK = """You are working in an Android Gradle project that contains UIAutomator tests for apps
installed on the connected Android emulator. adb is available.

The test class `{cls}` (file app/src/androidTest/java/org/uitestgen/harness/generated/{cls}.kt) passed on
the previous version of the app {package}. The app's user interface has changed since then and the
test now fails:

{failure}

Task: repair this test so that it passes on the installed app and still checks every expected result
of the scenario below. Do not remove or weaken assertions, do not tap by screen coordinates, do not
modify any other file of the project, and do not modify, uninstall or reinstall the app. Before every
run the app's data is cleared with `adb shell pm clear {package}`.
You may inspect the app on the emulator (for example `adb shell uiautomator dump` and screenshots)
and build and run the test:
    ./gradlew :app:assembleDebug :app:assembleDebugAndroidTest
    adb install -r -t app/build/outputs/apk/debug/app-debug.apk
    adb install -r -t app/build/outputs/apk/androidTest/debug/app-debug-androidTest.apk
    adb shell pm clear {package}
    adb shell am instrument -w -r -e class {gen_package}.{cls} org.uitestgen.harness.test/androidx.test.runner.AndroidJUnitRunner
Time limit: {minutes} minutes. Stop when the test passes reliably and reply with a one-line summary.

{scenario}
"""


def cmd_repair_agent(device, args):
    log = OUT / "repair_agent.jsonl"
    done = {e["run_id"] for e in load_jsonl(log)}
    trig = {e["run_id"]: e for e in load_jsonl(OUT / "trigger.jsonl")}
    scenarios = {json.loads(p.read_text())["scenario_id"]: json.loads(p.read_text()) for p in SCENARIOS.glob("*.json")}
    for t in stable_tests():
        if t["method"] != "C2" or t["scenario_id"] not in PAIRED or t["run_id"] in done:
            continue
        tr = trig.get(t["run_id"])
        entry = {k: v for k, v in t.items() if k != "kt"}
        if tr is None or not tr["broken"]:
            append(log, dict(entry, status="not_broken"))
            continue
        app = APPS[t["package"]]
        install_app(device, CHANGED[app])
        cell = OUT / "agent" / t["run_id"]
        ws = agent.prepare_workspace(cell / "workspace")
        gen_dir = ws / "app/src/androidTest/java/org/uitestgen/harness/generated"
        (gen_dir / (t["class"] + ".kt")).write_text(t["kt"].read_text(encoding="utf-8"), encoding="utf-8")
        sc = Scenario.from_dict(scenarios[t["scenario_id"]])
        prompt = REPAIR_TASK.format(cls=t["class"], package=t["package"], failure=tr["failure"][:1200],
                                    gen_package=runner.GENERATED_PACKAGE, minutes=args.agent_minutes,
                                    scenario=sc.prompt_block())
        (ws / "TASK.txt").write_text(prompt, encoding="utf-8")
        start = time.perf_counter()
        call = llm.run_agent(t["provider"], prompt, ws, timeout=args.agent_minutes * 60 + 60, env=agent.agent_env())
        seconds = time.perf_counter() - start
        (cell / "agent_transcript.txt").write_text(call.stdout or "", encoding="utf-8")
        src_path = gen_dir / (t["class"] + ".kt")
        source = src_path.read_text(encoding="utf-8") if src_path.exists() else None
        if source:
            (cell / (t["class"] + ".kt")).write_text(source, encoding="utf-8")
        changed = source is not None and source != t["kt"].read_text(encoding="utf-8")
        for name in (".gradle", ".kotlin", "build", "app/build"):
            import shutil
            shutil.rmtree(ws / name, ignore_errors=True)
        entry.update(status="completed" if call.ok and source else ("timeout" if call.error.startswith("timeout") else "agent_error"),
                     changed=changed, seconds=round(seconds, 1), usage=[call.usage], error=call.error[:300])
        append(log, entry)
        print("repair_agent", t["run_id"], entry["status"], round(seconds), flush=True)
        install_app(device, CLEAN[app])


def cmd_verify(device, args):
    from build_defects import DEFECTS  # noqa: E402
    log = OUT / "verify.jsonl"
    done = {(e["kind"], e["run_id"]) for e in load_jsonl(log)}
    items = []
    for e in load_jsonl(OUT / "repair_ir.jsonl"):
        if e.get("status") in ("repaired", "unchanged"):
            kt = OUT / "ir" / e["run_id"] / (e["repaired_class"] + ".kt")
            items.append(("ir", e, e["repaired_class"], kt))
    for e in load_jsonl(OUT / "repair_agent.jsonl"):
        if e.get("status") == "completed":
            items.append(("agent", e, e["class"], OUT / "agent" / e["run_id"] / (e["class"] + ".kt")))
    items = [i for i in items if (i[0], i[1]["run_id"]) not in done]
    if not items:
        return
    # agent classes keep the original name, IR classes end with _R: no collisions
    build_and_install(device, [(cls, kt.read_text(encoding="utf-8")) for _, _, cls, kt in items])
    defect_of = {sc: d for d in DEFECTS for sc in d["scenarios"]}
    results = {(k, e["run_id"]): {"kind": k, "run_id": e["run_id"], "scenario_id": e["scenario_id"],
                                   "provider": e["provider"], "class": cls} for k, e, cls, _ in items}
    for package, app in APPS.items():
        group = [i for i in items if i[1]["package"] == package]
        if not group:
            continue
        install_app(device, CHANGED[app])
        for k, e, cls, _ in group:
            runs = [r.to_dict() for r in runner.run_repeated(device, cls, package, 3)]
            results[(k, e["run_id"])].update(changed_runs=runs, changed_passes=sum(r["outcome"] == "pass" for r in runs))
        for d in [d for d in DEFECTS if d["app"] == app]:
            install_app(device, CORPUS / "ui_change" / (d["name"] + ".apk"))
            for k, e, cls, _ in group:
                if defect_of.get(e["scenario_id"], {}).get("name") != d["name"]:
                    continue
                runs = [r.to_dict() for r in runner.run_repeated(device, cls, package, 3)]
                res = results[(k, e["run_id"])]
                res.update(defect=d["name"], defect_runs=runs,
                           detected=all(r["outcome"] != "pass" for r in runs),
                           detected_by_assertion=all(r["outcome"] != "pass" and r["message"].startswith("java.lang.AssertionError") for r in runs))
        install_app(device, CLEAN[app])
    for res in results.values():
        res["success"] = res.get("changed_passes") == 3 and bool(res.get("detected_by_assertion"))
        append(log, res)
        print("verify", res["kind"], res["run_id"], res.get("changed_passes"), res.get("detected_by_assertion"), flush=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("stage", choices=("trigger", "repair_ir", "repair_agent", "verify"))
    parser.add_argument("--agent-minutes", type=int, default=20)
    parser.add_argument("--serial", default=None)
    args = parser.parse_args(argv)
    sys.path.insert(0, str(ROOT / "scripts"))
    device = Device(serial=args.serial)
    device.disable_animations()
    {"trigger": cmd_trigger, "repair_ir": cmd_repair_ir, "repair_agent": cmd_repair_agent,
     "verify": cmd_verify}[args.stage](device, args)
    for path in runner.GENERATED_DIR.glob("*.kt"):
        path.unlink()


if __name__ == "__main__":
    main()
