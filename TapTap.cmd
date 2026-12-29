@echo off
cd /d "%~dp0"
echo Keep this window open until the import finishes.
where py >nul 2>nul
if errorlevel 1 (
 python -B scripts/board.py connect --profile private --taptap
) else (
 py -3 -B scripts/board.py connect --profile private --taptap
)
if errorlevel 1 pause
