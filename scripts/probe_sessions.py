"""Probe of CLI session resumption before iteration 3 (protocol 3): three turns per provider.

    python scripts/probe_sessions.py [--providers claude,codex,agy] [--out results/iter3/debug/session_probe.json]

Checks that (1) the conversation is kept (turn 2 and 3 need the facts of turn 1), (2) the usage
object of each turn, to see whether it is per turn or cumulative, and (3) how much of the input is
cached on resumed turns. Raw stdout of every call is stored next to the summary.
"""
import argparse
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from uitestgen import llm  # noqa: E402

TURNS = [
    "Remember two facts: the code word is 'heron' and the number is 41. Reply with OK only.",
    "What is the code word? Reply with the word only.",
    "Add 1 to the number I gave you. Reply with the result only.",
]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--providers", default="claude,codex,agy")
    parser.add_argument("--out", type=Path, default=ROOT / "results" / "iter3" / "debug" / "session_probe.json")
    args = parser.parse_args(argv)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    report = {}
    for provider in args.providers.split(","):
        session = llm.Session(provider)
        turns = []
        for prompt in TURNS:
            call = session.send(prompt)
            turns.append({"prompt": prompt, "ok": call.ok, "text": call.text.strip(), "seconds": round(call.seconds, 1),
                          "usage": call.usage, "error": call.error, "raw_tail": call.raw_tail})
            print(provider, session.id, call.ok, repr(call.text.strip()[:40]), json.dumps(call.usage)[:300], flush=True)
            if not call.ok:
                break
        report[provider] = {"session_id": session.id, "turns": turns,
                            "remembers": len(turns) == 3 and "heron" in turns[1]["text"].lower() and "42" in turns[2]["text"]}
        session.close()
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=1))
    print({p: r["remembers"] for p, r in report.items()})


if __name__ == "__main__":
    main()
