---
description: 통합 컴퓨터 일일 자동화 루틴 - 시스템 리포지토리 동기화, 메모리 브레인 셋업 및 에이전트/봇 백그라운드 기동
---
// turbo-all
Triggered when the user says "/start-day", "/sync_brain_setup", "브레인 셋업해줘", "메모리 동기화 해줘", "컴퓨터 루틴 세팅해줘", "오늘 작업을 시작해보자", "오늘 새로 작업을 시작해보자"

1. 현재 작업 중인 메인 에이전트 소스코드를 GitHub에서 최신 버전으로 업데이트합니다.
`git pull`

2. 최신 `luca_brain` (장기 메모리 및 DB 허브) 데이터를 동기화합니다. 저장소가 없으면 클론합니다.
`if (!(Test-Path "luca_brain")) { git clone https://github.com/sunjongos/luca_brain.git } else { cd luca_brain; git pull; cd .. }`

3. 메모리 서버가 데이터를 참조할 수 있도록 브레인 데이터를 동기화합니다. (심볼릭 링크/복사본 활용)
`Copy-Item -Path "luca_brain\luca_memory.db" -Destination "memory_layer\luca_memory.db" -Force -ErrorAction SilentlyContinue`
`Copy-Item -Path "luca_brain\memory_layer\luca_memory.db" -Destination "memory_layer\luca_memory.db" -Force -ErrorAction SilentlyContinue`

4. 보안이 적용된 메모리 서버를 백그라운드 환경에서 시작합니다. (하드코딩 키가 아닌 .env 활용)
`Start-Process -FilePath "python" -ArgumentList "memory_layer\memory_server.py" -WindowStyle Hidden`

5. 백그라운드 텔레그램 봇이나 런타임을 구동합니다. (OpenClaw, SuperAgent, Claude 봇 자동 실행)
`Start-Process -FilePath "C:\Users\sunjo\Desktop\luca 연구자동화에이전트\telegram_bot\start_luca_bot.bat" -WindowStyle Hidden`
`Start-Process -FilePath "C:\Users\sunjo\Desktop\luca-research-automation\start_luca_bot.bat" -WindowStyle Hidden`
`Start-Process -FilePath "C:\Users\sunjo\Desktop\mybot_ver2(소놀봇_클로드용)\mybot_ver2(소놀봇_클로드용)\mybot_autoexecutor.bat" -WindowStyle Hidden`
`# Start-Process -FilePath "python" -ArgumentList "agents\luca\run_youtube_pipeline.py" -WindowStyle Hidden`
