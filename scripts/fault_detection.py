"""Fault detection of generated tests on the seeded-defect builds (protocol 2, data/iter2/protocol.json).

    python scripts/fault_detection.py results/iter2 results/pilot results/pilot_v2

For every generated test of a result directory whose scenario has a defect build and which
passed at least one of its runs on the original build, the test is run 3 times on the defect
build (no model call). The defect counts as detected if all 3 runs fail. The tests of one result
directory are compiled together into the harness (one build), with a per-test build as fallback.
After the runs of a defect the original APK is reinstalled. Results are appended to
results/fault_detection/fd.jsonl (resumable: finished (source, run_id) pairs are skipped).
"""
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from uitestgen import runner  # noqa: E402
from uitestgen.device import Device  # noqa: E402
from uitestgen.emit_uiautomator import class_name_for  # noqa: E402

CORPUS = ROOT.parent / "corpus"
CLEAN_APK = {
    "Jetchat": CORPUS / "compose-samples/Jetchat/app/build/outputs/apk/debug/app-debug.apk",
    "Reply": CORPUS / "compose-samples/Reply/app/build/outputs/apk/debug/app-debug.apk",
}
PACKAGE = {"Jetchat": "com.example.compose.jetchat", "Reply": "com.example.reply"}
OUT = ROOT / "results" / "fault_detection"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def candidates(result_dir: Path, defect_of: dict):
    """Tests of a result directory that are eligible for fault detection."""
    rows = [json.loads(l) for l in (result_dir / "runs.jsonl").read_text().splitlines() if l.strip()]
    for row in rows:
        defect = defect_of.get(row["scenario_id"])
        source = result_dir / "runs" / row["run_id"] / (class_name_for(row["run_id"]) + ".kt")
        clean_pass = sum(r["outcome"] == "pass" for r in row["runs"])
        yield row, defect, source, clean_pass


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("result_dirs", nargs="+", type=Path)
    parser.add_argument("--repeats", type=int, default=3)
    parser.add_argument("--serial", default=None)
    parser.add_argument("--out", type=Path, default=OUT)
    parser.add_argument("--dry-run", action="store_true", help="list the eligible tests only")
    args = parser.parse_args(argv)
    defects = json.loads((ROOT / "data" / "defects" / "defects.json").read_text())
    defect_of = {sc: d for d in defects for sc in d["scenarios"]}
    for d in defects:
        apk = CORPUS / "defects" / (d["name"] + ".apk")
        assert sha256(apk) == d["apk_sha256"], "defect APK changed: " + d["name"]
    args.out.mkdir(parents=True, exist_ok=True)
    log = args.out / "fd.jsonl"
    done = set()
    if log.exists():
        done = {(r["source"], r["run_id"]) for r in map(json.loads, log.read_text().splitlines())}
    if args.dry_run:
        for result_dir in args.result_dirs:
            for row, defect, source, clean_pass in candidates(result_dir, defect_of):
                if defect:
                    print(result_dir.name, row["run_id"], defect["name"], "clean passes", clean_pass,
                          "test" if source.exists() else "NO TEST")
        return
    device = Device(serial=args.serial)
    device.disable_animations()

    def write(entry):
        with log.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(entry, ensure_ascii=False) + "\n")

    for result_dir in args.result_dirs:
        source_name = result_dir.resolve().relative_to(ROOT).as_posix()
        todo = []
        for row, defect, source, clean_pass in candidates(result_dir, defect_of):
            if (source_name, row["run_id"]) in done:
                continue
            base = {"source": source_name, "run_id": row["run_id"], "scenario_id": row["scenario_id"],
                    "method": row["method"], "provider": row["provider"],
                    "screen_format": row.get("screen_format"), "clean_passes": clean_pass,
                    "clean_runs": len(row["runs"]), "defect": defect["name"] if defect else None}
            if defect is None:
                continue
            if not source.exists() or clean_pass == 0:
                write(dict(base, eligible=False, reason="no test" if not source.exists() else "no clean pass"))
                continue
            todo.append((base, source, defect))
        if not todo:
            continue
        # one build for all tests of this result directory; per-test build if that fails
        for i, (base, source, _) in enumerate(todo):
            runner.install_test_source(source.read_text(encoding="utf-8"), source.stem, clean=(i == 0))
        build = runner.build()
        groups = [todo] if build.ok else [[t] for t in todo]
        for group in groups:
            if len(groups) > 1:
                runner.install_test_source(group[0][1].read_text(encoding="utf-8"), group[0][1].stem)
                build = runner.build()
                if not build.ok:
                    write(dict(group[0][0], eligible=False, reason="build failed", build_log=build.log_tail[-800:]))
                    continue
            runner.install(device)
            for defect_name in sorted({d["name"] for _, _, d in group}):
                defect = next(d for _, _, d in group if d["name"] == defect_name)
                device.run("install", "-r", str(CORPUS / "defects" / (defect_name + ".apk")), timeout=180)
                for base, source, d in group:
                    if d["name"] != defect_name:
                        continue
                    runs = runner.run_repeated(device, source.stem, PACKAGE[d["app"]], args.repeats)
                    outcomes = [r.outcome for r in runs]
                    entry = dict(base, eligible=True, defect_runs=[r.to_dict() for r in runs],
                                 defect_outcomes=outcomes,
                                 detected=all(o != "pass" for o in outcomes),
                                 partially=any(o != "pass" for o in outcomes) and not all(o != "pass" for o in outcomes),
                                 finished_utc=dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"))
                    write(entry)
                    print(source_name, base["run_id"], defect_name, outcomes, flush=True)
                device.run("install", "-r", str(CLEAN_APK[defect["app"]]), timeout=180)
    for path in runner.GENERATED_DIR.glob("*.kt"):
        path.unlink()


if __name__ == "__main__":
    main()
