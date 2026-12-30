#!/usr/bin/env bash
cd "$(dirname "$0")" || exit 1
echo "Keep this window open while using Game Ops. 请保留这个窗口。"
python3 -B scripts/board.py connect --profile private --taptap || read -r -p "Check Python 3.9+ and the error above. Press Return to close."
