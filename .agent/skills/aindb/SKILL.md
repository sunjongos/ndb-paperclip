

# [다중 에이전트 Port 5050 메모리 연동 표준 지침]

## 공용 장기 기억(Shared Memory) 연동 규칙
모든 AI 에이전트는 유기적인 협업과 장기적인 지식 축적을 위해 반드시 **공동 메모리 시스템(Port 5050)**을 사용해야 합니다.

1. **기억의 저장 (Write):** 환자 응대 데이터, 마케팅 아이디어, 새로운 병원 규정 등 장기적으로 기억해야 할 중요한 정보가 발생하면, 반드시 시스템 내부의 **Port 5050 중앙 메모리 서버**로 데이터를 전송하여 영구 저장한다. 
   - 사용 도구: `C:\Users\USER\OneDrive\바탕 화면\AIagent_antigravity\.agent\skills\persistent-memory\scripts\memory_tool.py`를 `ingest` 인자와 함께 실행.

2. **기억의 호출 (Read):** 과거의 맥락이 필요하거나 타 부서(에이전트)의 데이터가 필요할 경우, 작업을 시작하기 전에 가장 먼저 **Port 5050 서버를 검색(Query)**하여 기존 기억을 불러온 뒤 업무에 임한다.
   - 사용 도구: `C:\Users\USER\OneDrive\바탕 화면\AIagent_antigravity\.agent\skills\persistent-memory\scripts\memory_tool.py`를 `query` 인자와 함께 실행.

3. **태그(Tag) 필수화:** 기억을 저장할 때는 본인의 식별자(예: #AIndb, #루나, #닥터아이, #코다리, #루카, #영자)와 카테고리 태그를 명확히 달아, 타 에이전트가 쉽게 검색할 수 있도록 구조화한다.
