#!/bin/sh
# Iteration 2 (protocol data/iter2/protocol.json). Held-out scenarios first, then the pilot scenarios.
# Resumable: finished cells in results/iter2/runs.jsonl are skipped.
set -u
cd "$(dirname "$0")/.."
PY=.venv/bin/python
HELD=jetchat_emoji,jetchat_info,reply_open_back
PILOT=jetchat_send,jetchat_profile,reply_search
OUT=results/iter2
$PY -u scripts/run_pilot.py --scenario-dir data/iter2/scenarios --scenarios $HELD --methods B2,C2 --out $OUT
$PY -u scripts/run_pilot.py --scenario-dir data/iter2/scenarios --scenarios $HELD --methods A,C --screen-format 2 --out $OUT
$PY -u scripts/run_pilot.py --scenario-dir data/iter2/scenarios --scenarios $PILOT --methods B2,C2 --out $OUT
echo ITER2_DONE
