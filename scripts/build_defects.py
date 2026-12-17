"""Build the seeded-defect versions of the corpus apps (fault detection of generated tests).

    python scripts/build_defects.py [--corpus ../corpus/compose-samples] [--only NAME]

Each defect changes one behaviour of Reply or Jetchat (android/compose-samples, commit 924e1b5)
so that the expected result of a scenario no longer holds while navigation still works. The
script applies the change in the corpus checkout, builds the debug APK, stores the APK under
corpus/defects/<name>.apk and the diff under data/defects/<name>.diff, and restores the file.
A good test must pass on the original build and fail on the defect build of its scenario.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
JAVA_HOME = "/Applications/Android Studio.app/Contents/jbr/Contents/Home"

DEFECTS = [
    {"name": "jetchat_send_noop", "app": "Jetchat", "scenarios": ["jetchat_send", "jetchat_emoji"],
     "description": "Send does nothing: the message is not added and the input field is not cleared.",
     "file": "app/src/main/java/com/example/compose/jetchat/conversation/UserInput.kt",
     "old": "        } else if (content.isNotBlank()) {\n            onMessageSent(content)\n        }\n        formattedTextState.clear()\n",
     "new": "        } else if (content.isNotBlank()) {\n            // seeded defect: message is not sent\n        }\n"},
    {"name": "jetchat_profile_wrong", "app": "Jetchat", "scenarios": ["jetchat_profile"],
     "description": "The drawer entry 'Taylor Brooks' opens the user's own profile (Ali Conors).",
     "file": "app/src/main/java/com/example/compose/jetchat/components/JetchatDrawer.kt",
     "old": 'ProfileItem("Taylor Brooks", colleagueProfile.photo, Profile(colleagueProfile.userId), selectedKey, onNavigate)',
     "new": 'ProfileItem("Taylor Brooks", colleagueProfile.photo, Profile(meProfile.userId), selectedKey, onNavigate)'},
    {"name": "jetchat_info_noclose", "app": "Jetchat", "scenarios": ["jetchat_info"],
     "description": "CLOSE does not dismiss the 'Functionality not available' dialog.",
     "file": "app/src/main/java/com/example/compose/jetchat/UiExtras.kt",
     "old": "            TextButton(onClick = onDismiss) {",
     "new": "            TextButton(onClick = {}) {"},
    {"name": "reply_wrong_email", "app": "Reply", "scenarios": ["reply_search", "reply_open_back"],
     "description": "Opening an email (from the inbox or the search results) opens the first email of the inbox.",
     "file": "app/src/main/java/com/example/reply/ui/ReplyHomeViewModel.kt",
     "old": "        val email = uiState.value.emails.find { it.id == emailId }\n",
     "new": "        val email = uiState.value.emails.first()  // seeded defect: ignores emailId\n"},
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build(app_dir: Path) -> Path:
    env = dict(os.environ, JAVA_HOME=JAVA_HOME)
    done = subprocess.run(["./gradlew", ":app:assembleDebug", "-q"], cwd=app_dir, env=env,
                          capture_output=True, text=True, timeout=1800)
    if done.returncode != 0:
        raise SystemExit("build failed in {}:\n{}".format(app_dir, (done.stdout + done.stderr)[-3000:]))
    return app_dir / "app/build/outputs/apk/debug/app-debug.apk"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--corpus", type=Path, default=ROOT.parent / "corpus" / "compose-samples")
    parser.add_argument("--only", default="")
    args = parser.parse_args(argv)
    out_apk = args.corpus.parent / "defects"
    out_apk.mkdir(exist_ok=True)
    out_diff = ROOT / "data" / "defects"
    out_diff.mkdir(parents=True, exist_ok=True)
    registry = []
    for defect in DEFECTS:
        if args.only and defect["name"] != args.only:
            continue
        app_dir = args.corpus / defect["app"]
        path = app_dir / defect["file"]
        original = path.read_text(encoding="utf-8")
        assert original.count(defect["old"]) == 1, "anchor not unique: " + defect["name"]
        try:
            path.write_text(original.replace(defect["old"], defect["new"]), encoding="utf-8")
            diff = subprocess.run(["git", "diff", "--", str(path.relative_to(args.corpus))],
                                  cwd=args.corpus, capture_output=True, text=True).stdout
            (out_diff / (defect["name"] + ".diff")).write_text(diff, encoding="utf-8")
            apk = build(app_dir)
            target = out_apk / (defect["name"] + ".apk")
            shutil.copy(apk, target)
        finally:
            path.write_text(original, encoding="utf-8")
        entry = {k: defect[k] for k in ("name", "app", "scenarios", "description", "file")}
        entry["apk_sha256"] = sha256(target)
        registry.append(entry)
        print("built", defect["name"], entry["apk_sha256"][:12])
    # rebuild the clean apps so that the corpus APKs match the original sources again
    for app in sorted({d["app"] for d in DEFECTS if not args.only or d["name"] == args.only}):
        build(args.corpus / app)
    if not args.only:
        (out_diff / "defects.json").write_text(json.dumps(registry, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
