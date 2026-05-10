@echo off
title NDB-Paperclip (CEO Dashboard)
color 0B
echo =======================================================
echo          NDB-PAPERCLIP MULTI-AGENT ORCHESTRATOR
echo =======================================================
echo.
echo Starting the Human-in-the-Loop Engine...
python "%~dp0orchestrator\ndb_paperclip.py"
pause
