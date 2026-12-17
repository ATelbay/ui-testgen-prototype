#!/bin/sh
# Iteration 3, experiment S (protocol 3, data/iter3/protocol.json): C2s and C2r interleaved.
set -u
cd "$(dirname "$0")/.."
.venv/bin/python -u scripts/run_pilot.py --scenario-dir data/iter2/scenarios --methods C2s,C2r --out results/iter3/S
echo ITER3_S_DONE
