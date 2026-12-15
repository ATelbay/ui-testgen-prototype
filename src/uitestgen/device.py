"""Thin adb wrapper: snapshots, input events and app state for the executor."""
import base64
from dataclasses import dataclass
import os
import re
from pathlib import Path
import shutil
import subprocess
import time
from typing import List, Optional, Sequence

from .snapshot import UiNode, parse_hierarchy

REMOTE_DUMP = "/sdcard/window_dump.xml"


def find_adb() -> str:
    candidates = [shutil.which("adb"),
                  os.path.expanduser("~/Library/Android/sdk/platform-tools/adb"),
                  os.path.join(os.environ.get("ANDROID_HOME", ""), "platform-tools", "adb")]
    for path in candidates:
        if path and Path(path).exists():
            return path
    raise FileNotFoundError("adb not found; set ANDROID_HOME or add platform-tools to PATH")


class DeviceError(RuntimeError):
    pass


@dataclass
class Snapshot:
    xml: str
    nodes: List[UiNode]
    captured_ms: float


class Device:
    def __init__(self, serial: Optional[str] = None, adb: Optional[str] = None,
                 settle_s: float = 1.0) -> None:
        self.adb = adb or find_adb()
        self.serial = serial
        self.settle_s = settle_s

    def _cmd(self, *args: str) -> List[str]:
        return [self.adb] + (["-s", self.serial] if self.serial else []) + list(args)

    def run(self, *args: str, timeout: float = 60, check: bool = True) -> subprocess.CompletedProcess:
        done = subprocess.run(self._cmd(*args), capture_output=True, text=True, timeout=timeout)
        if check and done.returncode != 0:
            raise DeviceError("adb {} failed: {}".format(" ".join(args), done.stderr.strip()))
        return done

    def shell(self, *args: str, timeout: float = 60, check: bool = True) -> str:
        return self.run("shell", *args, timeout=timeout, check=check).stdout

    # --- state --------------------------------------------------------------------
    def disable_animations(self) -> None:
        for key in ("window_animation_scale", "transition_animation_scale", "animator_duration_scale"):
            self.shell("settings", "put", "global", key, "0")

    def reset_app(self, package: str) -> None:
        self.shell("am", "force-stop", package)
        self.shell("pm", "clear", package)

    def launch(self, package: str) -> None:
        activity = self.shell("cmd", "package", "resolve-activity", "--brief", package).strip().splitlines()[-1]
        if "/" not in activity:
            raise DeviceError("cannot resolve launcher activity of {}: {}".format(package, activity))
        self.shell("am", "start", "-W", "-n", activity)
        time.sleep(self.settle_s * 2)

    def foreground_package(self) -> str:
        out = self.shell("dumpsys", "activity", "activities")
        for line in out.splitlines():
            if "topResumedActivity=" in line:
                for token in line.split():
                    if "/" in token:
                        return token.split("/")[0]
        return ""

    # --- snapshot -----------------------------------------------------------------
    def snapshot(self) -> Snapshot:
        """Snapshot of the current screen; ``snapshot_mode`` selects the source."""
        if getattr(self, "snapshot_mode", "uiautomator") == "instrumentation":
            return self.snapshot_all_windows()
        start = time.perf_counter()
        self.shell("uiautomator", "dump", REMOTE_DUMP, timeout=30)
        xml = self.run("exec-out", "cat", REMOTE_DUMP, timeout=30).stdout
        elapsed = (time.perf_counter() - start) * 1000.0
        return Snapshot(xml=xml, nodes=parse_hierarchy(xml), captured_ms=elapsed)

    def snapshot_all_windows(self) -> Snapshot:
        """All interactive windows via UiDevice.dumpWindowHierarchy (harness DumpTest).

        Requires the harness and its test APK to be installed (``runner.install``).
        """
        start = time.perf_counter()
        out = self.run("shell", "am", "instrument", "-w", "-r", "-e", "class",
                       "org.uitestgen.harness.DumpTest",
                       "org.uitestgen.harness.test/androidx.test.runner.AndroidJUnitRunner",
                       timeout=60, check=False).stdout
        match = re.search(r"dump_xml=(\S+)", out)
        if not match:
            raise DeviceError("DumpTest failed: " + out[-800:])
        xml = base64.b64decode(match.group(1)).decode("utf-8")
        elapsed = (time.perf_counter() - start) * 1000.0
        return Snapshot(xml=xml, nodes=parse_hierarchy(xml), captured_ms=elapsed)

    # --- input --------------------------------------------------------------------
    def tap_node(self, node: UiNode) -> None:
        left, top, right, bottom = node.bounds
        self.shell("input", "tap", str((left + right) // 2), str((top + bottom) // 2))
        time.sleep(self.settle_s)

    def replace_text(self, node: UiNode, text: str) -> None:
        self.tap_node(node)
        self.shell("input", "keycombination", "113", "29")  # CTRL+A
        self.shell("input", "keyevent", "67")  # DEL
        if text:
            self.shell("input", "text", _adb_text(text))
        time.sleep(self.settle_s)

    def back(self) -> None:
        self.shell("input", "keyevent", "4")
        time.sleep(self.settle_s)

    def screenshot(self, path: Path) -> None:
        data = subprocess.run(self._cmd("exec-out", "screencap", "-p"), capture_output=True, timeout=30).stdout
        path.write_bytes(data)


def _adb_text(text: str) -> str:
    """Escape text for ``adb shell input text`` (spaces as %s, shell metacharacters quoted)."""
    out = []
    for ch in text:
        if ch == " ":
            out.append("%s")
        elif ch in "\\'\"`$&|;<>()*~!?#[]{}":
            out.append("\\" + ch)
        else:
            out.append(ch)
    return "".join(out)


def nodes_of(snapshot_nodes: Sequence[UiNode], indices: Sequence[int]) -> List[UiNode]:
    return [snapshot_nodes[i] for i in indices]
