#!/bin/zsh
set -euo pipefail
PY="/Users/jupiter/dev/.venvs/trisynapsnet-e10/bin/python"
DIR="/Users/jupiter/dev/agent_workspaces/Main/01 Projects/GitHub Pinned/worktrees/trisynapsnet-e37/scripts"

echo "=== 1/7: E91 u0.19 R0.8 ==="
"$PY" -I "$DIR/e91_ca3_dynamics.py" u0.19 R0.8

echo "=== 2/7: E92 u0.07 R0.8 dg_4x10_s1.0_D2048 ==="
"$PY" -I "$DIR/e92_dale_dg.py" ca3 u0.07 R0.8 dg_4x10_s1.0_D2048

echo "=== 3/7: E92 u0.07 R0.67 dg_4x10_s1.0_D2048 ==="
"$PY" -I "$DIR/e92_dale_dg.py" ca3 u0.07 R0.67 dg_4x10_s1.0_D2048

echo "=== 4/7: E92 u0.19 R0.8 dg_4x10_s1.0_D2048 ==="
"$PY" -I "$DIR/e92_dale_dg.py" ca3 u0.19 R0.8 dg_4x10_s1.0_D2048

echo "=== 5/7: E92 u0.19 R0.67 dg_4x10_s1.0_D2048 ==="
"$PY" -I "$DIR/e92_dale_dg.py" ca3 u0.19 R0.67 dg_4x10_s1.0_D2048

echo "=== 6/7: E92 u0.07 R0.8 dg_8x5_s1.0_D2048 (sensitivity) ==="
"$PY" -I "$DIR/e92_dale_dg.py" ca3 u0.07 R0.8 dg_8x5_s1.0_D2048

echo "=== 7/7: E92 u0.19 R0.8 dg_8x5_s1.0_D2048 (sensitivity) ==="
"$PY" -I "$DIR/e92_dale_dg.py" ca3 u0.19 R0.8 dg_8x5_s1.0_D2048

echo "=== ALL E91/E92 MPS RUNS COMPLETE ==="
