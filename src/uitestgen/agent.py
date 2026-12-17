"""Method A of the pilot: a coding agent writes the UIAutomator test itself.

Each session gets a fresh copy of the harness project (without build outputs and
without other generated tests), the scenario with its expected results, and access to
the emulator through adb. The agent may inspect screens, build and run its test, and
fix it. It gets no access to the framework code, the audit reference or other runs.
After the session only the agent's test class is taken over into the evaluation
harness; it is then built and run like the tests of methods B and C.
"""
from dataclasses import asdict, dataclass
import os
from pathlib import Path
import shutil
import time
from typing import Any, Dict, Optional

from . import llm
from .device import find_adb
from .planner import Scenario
from .runner import GENERATED_PACKAGE, HARNESS, JAVA_HOME

_IGNORE = shutil.ignore_patterns(".gradle", ".kotlin", "build", "*.kt.bak")

TASK = """You are working in an Android Gradle project that contains UIAutomator tests for apps
installed on the connected Android emulator. adb is available.

Task: write ONE UIAutomator (androidx.test.uiautomator) test class that automates the
scenario below and checks every expected result.

- App under test: package {package}. It is already installed. Do not modify, uninstall or
  reinstall it.
- Write the class `{cls}` in package {gen_package}, file
  app/src/androidTest/java/org/uitestgen/harness/generated/{cls}.kt.
  Do not modify any other file of the project.
- The test must start the app itself (the helper org.uitestgen.harness.AppLauncher.launch(packageName)
  is available) and must not depend on state left by earlier runs: before every run the app's
  data is cleared with `adb shell pm clear {package}`.
- You may inspect the app on the emulator (for example `adb shell uiautomator dump` and
  screenshots) and build and run your test:
    ./gradlew :app:assembleDebug :app:assembleDebugAndroidTest
    adb install -r -t app/build/outputs/apk/debug/app-debug.apk
    adb install -r -t app/build/outputs/apk/androidTest/debug/app-debug-androidTest.apk
    adb shell pm clear {package}
    adb shell am instrument -w -r -e class {gen_package}.{cls} org.uitestgen.harness.test/androidx.test.runner.AndroidJUnitRunner
- Time limit: {minutes} minutes. Stop when the test passes reliably and reply with a one-line summary.

{scenario}
"""


@dataclass
class AgentResult:
    provider: str
    scenario_id: str
    class_name: str
    status: str  # completed | no_test | agent_error | timeout
    test_source: Optional[str]
    call: Dict[str, Any]
    seconds: float
    workspace: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def prepare_workspace(root: Path) -> Path:
    if root.exists():
        shutil.rmtree(root)
    shutil.copytree(HARNESS, root, ignore=_IGNORE)
    generated = root / "app/src/androidTest/java/org/uitestgen/harness/generated"
    for old in generated.glob("*.kt"):
        old.unlink()
    # Hand-written checks of the harness are not shown to the agent.
    for name in ("SmokeReplyTest.kt", "ProbeTest.kt", "DumpTest.kt"):
        path = root / "app/src/androidTest/java/org/uitestgen/harness" / name
        if path.exists():
            path.unlink()
    (root / "local.properties").write_text(
        "sdk.dir={}\n".format(os.path.expanduser("~/Library/Android/sdk")), encoding="utf-8")
    return root


def agent_env() -> Dict[str, str]:
    env = dict(os.environ)
    if Path(JAVA_HOME).exists():
        env["JAVA_HOME"] = JAVA_HOME
    env["ANDROID_HOME"] = os.path.expanduser("~/Library/Android/sdk")
    env["PATH"] = os.path.dirname(find_adb()) + os.pathsep + env.get("PATH", "")
    return env


def run(scenario: Scenario, provider: str, class_name: str, workspace: Path,
        minutes: int = 20) -> AgentResult:
    workspace = Path(workspace).resolve()
    prepare_workspace(workspace)
    prompt = TASK.format(package=scenario.package, cls=class_name, gen_package=GENERATED_PACKAGE,
                         minutes=minutes, scenario=scenario.prompt_block())
    (workspace / "TASK.txt").write_text(prompt, encoding="utf-8")
    start = time.perf_counter()
    call = llm.run_agent(provider, prompt, workspace, timeout=minutes * 60 + 60, env=agent_env())
    seconds = time.perf_counter() - start
    (workspace.parent / "agent_transcript.txt").write_text(call.stdout or "", encoding="utf-8")
    test_file = workspace / "app/src/androidTest/java/org/uitestgen/harness/generated" / (class_name + ".kt")
    source = test_file.read_text(encoding="utf-8") if test_file.exists() else None
    if source is None:
        status = "no_test"
    elif call.error.startswith("timeout"):
        status = "timeout"
    elif not call.ok:
        status = "agent_error"
    else:
        status = "completed"
    # Build outputs are large and not needed for the audit.
    for name in (".gradle", ".kotlin", "build", "app/build"):
        shutil.rmtree(workspace / name, ignore_errors=True)
    return AgentResult(provider, scenario.scenario_id, class_name, status, source, call.to_dict(),
                       seconds, str(workspace))
