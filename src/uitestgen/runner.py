"""Compile and run UIAutomator test classes in the Android harness project.

A test class is copied into the harness's ``generated`` package, the harness
and its androidTest APK are built and installed, and the class is run with
``am instrument``. Before every run the app under test is force-stopped and
its data cleared, so each run starts from the same state.
"""
from dataclasses import asdict, dataclass
import os
from pathlib import Path
import re
import shutil
import subprocess
import time
from typing import List, Optional

from .device import Device

ROOT = Path(__file__).resolve().parents[2]
HARNESS = ROOT / "harness"
GENERATED_DIR = HARNESS / "app/src/androidTest/java/org/uitestgen/harness/generated"
GENERATED_PACKAGE = "org.uitestgen.harness.generated"
TEST_RUNNER = "org.uitestgen.harness.test/androidx.test.runner.AndroidJUnitRunner"
APP_APK = HARNESS / "app/build/outputs/apk/debug/app-debug.apk"
TEST_APK = HARNESS / "app/build/outputs/apk/androidTest/debug/app-debug-androidTest.apk"
JAVA_HOME = "/Applications/Android Studio.app/Contents/jbr/Contents/Home"


@dataclass
class BuildResult:
    ok: bool
    seconds: float
    log_tail: str


@dataclass
class RunResult:
    outcome: str  # pass | fail | error | timeout | crash
    seconds: float
    message: str

    def to_dict(self):
        return asdict(self)


def _env():
    env = dict(os.environ)
    if Path(JAVA_HOME).exists():
        env["JAVA_HOME"] = JAVA_HOME
    return env


def install_test_source(kotlin_source: str, class_name: str, clean: bool = True) -> Path:
    """Place one test class into the generated package (others removed if ``clean``)."""
    GENERATED_DIR.mkdir(parents=True, exist_ok=True)
    if clean:
        for old in GENERATED_DIR.glob("*.kt"):
            old.unlink()
    path = GENERATED_DIR / (class_name + ".kt")
    path.write_text(kotlin_source, encoding="utf-8")
    return path


def build(timeout: float = 900) -> BuildResult:
    start = time.perf_counter()
    try:
        done = subprocess.run(["./gradlew", ":app:assembleDebug", ":app:assembleDebugAndroidTest",
                               "-q", "--console=plain"],
                              cwd=HARNESS, capture_output=True, text=True, timeout=timeout, env=_env())
        ok = done.returncode == 0
        log = (done.stdout + done.stderr)[-4000:]
    except subprocess.TimeoutExpired as exc:
        ok, log = False, "build timeout after {} s".format(timeout)
    return BuildResult(ok=ok, seconds=time.perf_counter() - start, log_tail=log)


def install(device: Device) -> None:
    device.run("install", "-r", "-t", str(APP_APK), timeout=180)
    device.run("install", "-r", "-t", str(TEST_APK), timeout=180)


_STATUS_RE = re.compile(r"INSTRUMENTATION_STATUS_CODE: (-?\d+)")


def parse_instrument_output(output: str) -> (str, str):
    """Outcome and message from raw ``am instrument -r`` output for one test."""
    codes = [int(c) for c in _STATUS_RE.findall(output)]
    stack = ""
    match = re.search(r"INSTRUMENTATION_STATUS: stack=(.*?)(?:\nINSTRUMENTATION_STATUS: |\nINSTRUMENTATION_STATUS_CODE)",
                      output, re.S)
    if match:
        stack = match.group(1).strip()
    if "Process crashed" in output or "INSTRUMENTATION_FAILED" in output:
        return "crash", (stack or output[-1500:])[:1500]
    final = [c for c in codes if c != 1]
    if not final:
        return "error", output[-1500:]
    code = final[-1]
    if code == 0:
        return "pass", ""
    if code == -2:
        return "fail", stack[:1500]
    return "error", (stack or output[-1500:])[:1500]


def run_test(device: Device, class_name: str, app_package: str, timeout: float = 180) -> RunResult:
    device.reset_app(app_package)
    start = time.perf_counter()
    try:
        output = device.run("shell", "am", "instrument", "-w", "-r", "-e", "class",
                            "{}.{}".format(GENERATED_PACKAGE, class_name), TEST_RUNNER,
                            timeout=timeout, check=False).stdout
    except subprocess.TimeoutExpired:
        device.shell("am", "force-stop", "org.uitestgen.harness", check=False)
        return RunResult("timeout", time.perf_counter() - start, "instrumentation timeout")
    outcome, message = parse_instrument_output(output)
    return RunResult(outcome, time.perf_counter() - start, message)


def run_repeated(device: Device, class_name: str, app_package: str, repeats: int = 3) -> List[RunResult]:
    return [run_test(device, class_name, app_package) for _ in range(repeats)]
