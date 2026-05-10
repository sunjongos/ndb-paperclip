---
description: 안티그래비티 업데이트 후 발생하는 MCP 서버 Timeout/EPERM 오류를 해결합니다.
---

안티그래비티(AIagent_antigravity)가 업데이트될 때마다 `mcp_config.json`의 일부 설정이 `npx.cmd -y package@latest` 형태로 초기화되어, 여러 MCP가 동시에 실행될 때 Windows NPM 캐시(npm-cache\_npx)에 락(Lock) 충돌이 일어나 "context deadline exceeded" 오류가 발생할 수 있습니다.

이 스크립트는 이를 감지하고 빠르고 안정적인 로컬 모듈 직접 실행 방식으로 설정을 복구합니다.

// turbo-all
1. `C:\Users\USER\.gemini\antigravity` 폴더가 존재하는지 확인합니다.
2. 해당 폴더에서 다음 패키지들이 로컬로 설치되도록 `npm install --no-fund --no-audit notebooklm-mcp @presto-ai/google-workspace-mcp stitch-mcp @playwright/mcp firebase-tools claude-skills-mcp @skillsmith/mcp-server` 명령을 백그라운드로 실행합니다. (명령은 C:\Users\USER\.gemini\antigravity 에서 실행)
3. `C:\Users\USER\.gemini\antigravity\mcp_config.json` 파일을 열고, 기존의 `npx.cmd` 대신 `node_modules\.bin\[패키지명].cmd` 절대 경로를 사용하도록 치환합니다 (예: notebooklm의 경우 `C:\\Users\\USER\\.gemini\\antigravity\\node_modules\\.bin\\notebooklm-mcp.cmd` 와 같이 수정하여 `-y` 또는 `@latest` 를 모두 제거합니다).
4. 수정 내용을 적용하여 MCP 서버의 타임아웃 오류를 즉시 해결합니다.
