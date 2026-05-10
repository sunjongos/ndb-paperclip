---
description: 일일 작업 종료 및 백업, 지식화 자동화 루틴 (Wiki 생성, Ontology 기록, GitHub 백업)
---
// turbo-all
Triggered when the user says "/finish-day", "오늘 작업 마무리하자", "오늘 마무리하자", "오늘 작업은 여기까지 합시다", "나 자러간다"

**[AI 에이전트 수행 지침]**
사용자가 일과를 종료하는 명령을 내리면, 아래 5단계를 순차적으로 수행하세요.

1. **오늘 작업 내용 요약**
   - 오늘 사용자와 나눈 대화 및 코딩/작업 내역을 분석하여, 핵심 성과와 변경 사항을 요약(Summary)합니다.

2. **장기 메모리에 저장**
   - 요약된 내용을 `luca_memory.db` 등 장기 메모리 스토어에 기록합니다. (필요 시 `memory_manager.py` 스크립트 도구를 호출하거나 메모리 API를 사용합니다.)

3. **LLM-Wiki 문서 생성**
   - 오늘 배운 내용, 주요 의사결정 사항이나 아키텍처 변경점 등을 바탕으로 `Luca_Memory_Vault/Wiki` 폴더 하위에 `~_LLM-Wiki.md` 형식의 마크다운 문서를 작성합니다.

4. **옵시디언 지식 그래프(Ontology) 기록**
   - 생성한 Wiki 내용과 키워드를 바탕으로 옵시디언 지식 그래프 노드를 연결할 수 있도록 `ontology_manager.py` 등을 활용하여 온톨로지(Ontology) 데이터를 업데이트합니다. (또는 마크다운 메타데이터/태그를 추가합니다.)

5. **GitHub 동기화 및 백업 (자동 실행 명령어)**
   - 위 지식화 작업이 모두 끝나면 파일들을 저장하고 아래의 Git 병합 및 푸시 명령어를 실행하여 안전하게 백업합니다.

`git add .`
`git commit -m "Auto-sync: Finish day (Knowledge update & Backup)"`
`git pull origin master --rebase`
`git push origin master`

`cd "C:\Users\sunjo\Desktop\luca 연구자동화에이전트"`
`git add .`
`git commit -m "Auto-sync: Finish day (Knowledge update & Backup)"`
`git pull origin main --rebase`
`git push origin main`
