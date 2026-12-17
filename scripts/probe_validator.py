"""Check snapshot-based validator verdicts against UIAutomator on the device.

For each screen: navigate there with adb, take a dump (snapshot 1), build the locator set
from it, count matches of every locator with UiDevice.findObjects (harness ProbeTest),
take a second dump (snapshot 2) and keep the screen only if the hierarchy did not change.
Validator verdict (found / ambiguous / absent) is compared with the UIAutomator count
(1 / >1 / 0).

Locator set per screen (deterministic): every distinct non-empty text and content
description as a single-attribute locator; for every clickable element, a label anchor
on each distinct text/description inside it; plus absent controls (values with an
appended suffix).

    python scripts/probe_validator.py   # requires the harness to be built and installed
"""
import base64
import json
from pathlib import Path
import re
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from uitestgen import runner  # noqa: E402
from uitestgen.device import Device  # noqa: E402
from uitestgen.locator import Locator, resolve  # noqa: E402
from uitestgen.validator import ABSENT, AMBIGUOUS, FOUND, IndexedValidator  # noqa: E402

OUT = ROOT / "results" / "analysis" / "probe"

# Screens: (screen id, package, list of navigation actions as locators to tap or ("text", value)).
SCREENS = [
    ("reply_inbox", "com.example.reply", []),
    ("reply_search", "com.example.reply", [{"class_name": "android.widget.EditText"}, ("type", "Bonjour")]),
    ("reply_articles", "com.example.reply", [{"clickable": True, "has_descendant": {"content_desc": "Articles"}}]),
    ("jetchat_conversation", "com.example.compose.jetchat", []),
    ("jetchat_drawer", "com.example.compose.jetchat",
     [{"clickable": True, "has_descendant": {"content_desc": "Open navigation drawer"}}]),
    ("jetchat_profile", "com.example.compose.jetchat",
     [{"clickable": True, "has_descendant": {"content_desc": "Open navigation drawer"}},
      {"clickable": True, "has_descendant": {"text": "Taylor Brooks"}}]),
]


def locator_set(nodes):
    seen, result = set(), []

    def add(data):
        key = json.dumps(data, sort_keys=True)
        if key not in seen:
            seen.add(key)
            result.append(data)

    for node in nodes:
        for field in ("text", "content_desc"):
            value = getattr(node, field)
            if value:
                add({field: value})
    depth_of = {n.index: n.depth for n in nodes}
    for node in nodes:
        if not node.clickable:
            continue
        for child in nodes[node.index + 1:]:
            if depth_of[child.index] <= node.depth:
                break
            for field in ("text", "content_desc"):
                value = getattr(child, field)
                if value:
                    add({"clickable": True, "has_descendant": {field: value}})
    for data in list(result[:5]):
        inner = data.get("has_descendant", data)
        field = next(iter(inner))
        add({field: inner[field] + " (absent)"})
    return result


def probe(device, locators):
    arg = base64.b64encode(json.dumps(locators).encode()).decode()
    out = device.run("shell", "am", "instrument", "-w", "-r", "-e", "locators", arg, "-e", "class",
                     "org.uitestgen.harness.ProbeTest", runner.TEST_RUNNER, timeout=180, check=False).stdout
    match = re.search(r"probe_results=(\S+)", out)
    if not match:
        raise RuntimeError("probe failed: " + out[-800:])
    return json.loads(base64.b64decode(match.group(1)))


def verdict_of_count(count):
    return FOUND if count == 1 else AMBIGUOUS if count > 1 else ABSENT


def navigate(device, package, actions):
    device.reset_app(package)
    device.launch(package)
    for action in actions:
        if isinstance(action, tuple):
            device.shell("input", "text", action[1])
            time.sleep(1.5)
            continue
        snap = device.snapshot()
        result = resolve(snap.nodes, IndexedValidator(snap.nodes), Locator.from_dict(action))
        if not result.matches:
            raise RuntimeError("navigation locator not found: {}".format(action))
        device.tap_node(snap.nodes[result.matches[0]])
        time.sleep(1.5)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    device = Device()
    device.disable_animations()
    runner.install(device)
    matrix = {v: {w: 0 for w in (FOUND, AMBIGUOUS, ABSENT)} for v in (FOUND, AMBIGUOUS, ABSENT)}
    screens = []
    for screen_id, package, actions in SCREENS:
        navigate(device, package, actions)
        first = device.snapshot()
        locators = locator_set(first.nodes)
        counts = probe(device, locators)
        second = device.snapshot()
        stable = first.xml == second.xml
        validator = IndexedValidator(first.nodes)
        rows, disagreements = [], []
        for data, res in zip(locators, counts):
            v = resolve(first.nodes, validator, Locator.from_dict(data))
            u = verdict_of_count(res["count"])
            rows.append({"locator": data, "validator": v.status, "validator_matches": len(v.matches),
                         "uiautomator_count": res["count"]})
            if stable:
                matrix[v.status][u] += 1
            if v.status != u or (v.status == AMBIGUOUS and len(v.matches) != res["count"]):
                disagreements.append(rows[-1])
        screens.append({"screen": screen_id, "package": package, "nodes": len(first.nodes),
                        "locators": len(locators), "stable": stable,
                        "disagreements": disagreements})
        (OUT / (screen_id + ".json")).write_text(json.dumps(rows, ensure_ascii=False, indent=1))
        print(screen_id, "nodes", len(first.nodes), "locators", len(locators), "stable", stable,
              "disagreements", len(disagreements))
    summary = {"matrix_validator_vs_uiautomator": matrix, "screens": screens}
    (OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1))
    print(json.dumps(matrix))


if __name__ == "__main__":
    main()
