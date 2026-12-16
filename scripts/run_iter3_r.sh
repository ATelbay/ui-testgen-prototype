#!/bin/sh
# Iteration 3 (protocol 3): fault detection of the S tests, then experiment R stage by stage.
set -u
cd "$(dirname "$0")/.."
PY=.venv/bin/python
$PY -u scripts/fault_detection.py results/iter3/S
for stage in trigger repair_ir repair_agent verify; do
  $PY -u scripts/run_iter3_r.py $stage || echo "STAGE_FAILED $stage"
done
echo ITER3_R_DONE
