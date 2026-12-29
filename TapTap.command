#!/bin/bash
cd "$(dirname "$0")" || exit 1
echo "请保留此窗口，完成导入后可关闭。"
python3 -B scripts/board.py connect --profile private --taptap || read -r -p "启动失败，请检查 Python 3.9+。回车关闭。"
