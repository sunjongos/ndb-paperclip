@echo off
REM Paperclip Execution Wrapper for Luca (Orchestrator)
REM This script is invoked by Paperclip's Bash Adapter.
REM The goal/task is passed as the first argument ()

echo [Paperclip -> Luca] Received Goal: 
cd c:\Users\sunjo\Desktop\AIagent_antigravity
python orchestrator\multi_agent_orchestrator.py 
