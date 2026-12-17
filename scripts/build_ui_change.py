"""Build the UI-change versions of the corpus apps and their seeded-defect variants (protocol 3, R).

    python scripts/build_ui_change.py [--corpus ../corpus/compose-samples]

A UI change renames labels that tests use as anchors while keeping behaviour and the expected
results of the scenarios (data/iter3/protocol.json, R.ui_change_builds). For every app the script
builds corpus/ui_change/<App>.apk, and for every seeded defect of protocol 2 the build
"UI change + defect" corpus/ui_change/<defect>.apk. Diffs go to data/iter3/ui_change/, checksums to
data/iter3/ui_change/builds.json. The corpus files are restored and the clean APKs put back
byte-identical (they are copied before and restored after, not rebuilt).
"""
import argparse
import hashlib
import os
import json
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(os.environ.get("UITESTGEN_ROOT", Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(ROOT / "scripts"))
from build_defects import DEFECTS, build  # noqa: E402

JETCHAT_STRINGS = "app/src/main/res/values/strings.xml"
UI_CHANGES = {
    "Jetchat": [
        (JETCHAT_STRINGS, '<string name="send">Send</string>', '<string name="send">Send message</string>'),
        (JETCHAT_STRINGS, '<string name="info">Information</string>', '<string name="info">Channel info</string>'),
        (JETCHAT_STRINGS, '<string name="emoji_selector_bt_desc">Show Emoji selector</string>',
         '<string name="emoji_selector_bt_desc">Emoji keyboard</string>'),
        (JETCHAT_STRINGS, '<string name="emoji_selector_desc">Emoji selector</string>',
         '<string name="emoji_selector_desc">Emoji panel</string>'),
        (JETCHAT_STRINGS, '<string name="navigation_drawer_open">Open navigation drawer</string>',
         '<string name="navigation_drawer_open">Open menu</string>'),
        ("app/src/main/java/com/example/compose/jetchat/UiExtras.kt", 'Text(text = "CLOSE")', 'Text(text = "Close")'),
    ],
    "Reply": [
        ("app/src/main/res/values/strings.xml", '<string name="messages">Messages</string>',
         '<string name="messages">messages</string>'),
    ],
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def apply(app_dir: Path, edits) -> dict:
    """Apply (file, old, new) edits; return the original contents for restoring."""
    originals = {}
    for rel, old, new in edits:
        path = app_dir / rel
        if rel not in originals:
            originals[rel] = path.read_text(encoding="utf-8")
        text = path.read_text(encoding="utf-8")
        assert text.count(old) == 1, "anchor not unique in {}: {}".format(rel, old)
        path.write_text(text.replace(old, new), encoding="utf-8")
    return originals


def restore(app_dir: Path, originals: dict) -> None:
    for rel, text in originals.items():
        (app_dir / rel).write_text(text, encoding="utf-8")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--corpus", type=Path, default=ROOT.parent / "corpus" / "compose-samples")
    args = parser.parse_args(argv)
    out_apk = args.corpus.parent / "ui_change"
    out_apk.mkdir(exist_ok=True)
    out_data = ROOT / "data" / "iter3" / "ui_change"
    out_data.mkdir(parents=True, exist_ok=True)
    registry = []
    for app, edits in UI_CHANGES.items():
        app_dir = args.corpus / app
        clean_apk = app_dir / "app/build/outputs/apk/debug/app-debug.apk"
        backup = out_apk / (app + ".clean.apk")
        shutil.copy(clean_apk, backup)
        variants = [(app, [])] + [(d["name"], [(d["file"], d["old"], d["new"])]) for d in DEFECTS if d["app"] == app]
        for name, extra in variants:
            originals = apply(app_dir, edits + extra)
            try:
                diff = subprocess.run(["git", "diff", "--", app], cwd=args.corpus, capture_output=True, text=True).stdout
                (out_data / (name + ".diff")).write_text(diff, encoding="utf-8")
                apk = build(app_dir)
                target = out_apk / (name + ".apk")
                shutil.copy(apk, target)
            finally:
                restore(app_dir, originals)
            registry.append({"name": name, "app": app, "ui_change": True, "defect": name if extra else None,
                             "apk_sha256": sha256(target)})
            print("built", name, registry[-1]["apk_sha256"][:12], flush=True)
        shutil.copy(backup, clean_apk)  # clean APK back, byte-identical
        backup.unlink()
    (out_data / "builds.json").write_text(json.dumps(registry, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
