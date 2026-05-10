<div align="center">
  <h1>🌌 AIagent Antigravity</h1>
  <p><strong>남양주 백병원 산하, 초거대 멀티-에이전트 인프라스트럭처 시스템</strong></p>
</div>

---

**AIagent Antigravity**는 단순한 대화형 챗봇을 넘어서, 시스템 **자가검증(Self-Correction)** 능력과 장기 기억 공유 시스템을 기반으로 작동하는 전사적 AI 아키텍처입니다. 의료 업무, 인사(HR) 자동화 시스템, 실시간 AICC CRM, 그리고 **프리미엄 유튜브 숏폼 비디오 생성**에 이르는 파괴적인 자동화 에코시스템을 구축합니다.

<br>

## ✨ 핵심 아키텍처 (Core Systems)

*   **👑 Luca 본부장 (Chief Orchestrator):** 시스템의 최상위 오케스트레이터이자 검증자
*   🧠 **온톨로지 메모리 서버 (Memory Layer - Port 5050):** 에이전트 간 기억 통합 (SQLite, Supabase, Google Sheets)
*   👨‍⚕️ **의료 AI AICC 코어 (AIndb & DR Eye & Serena):** Vapi 보이스 AI & Solapi 문자 고객 자동 커뮤니케이션 / 의료 진단 보조 / CRM 총괄 및 실시간 기사 배포(Serena CRM 팀장)
*   💻 **개발 & 보안 (Kodari & Kyungsoo):** 무결점 워크플로우 개발 및 사이버 수사/보안 점검
*   🎬 **미디어 프로덕션 (Luna, Youngshik, Youngja, Arin):** 프리미엄 숏폼 비디오 기획(Luna) 및 렌더링/업로드(Youngshik), UI/UX 디자인, 인스타그램 마케팅
*   🎓 **학술 및 리서치 (Paper-Wright):** SCI급 학술 논문 병렬 작성 파이프라인

> 📌 **전체 에이전트 상세 R&R 및 조직도는 [`architecture.md`](architecture.md) 파일에서 확인하실 수 있습니다.**

<br>

## 🎬 Premium Shorts Automation (`make-shorts-premium`)

이 저장소에 내장된 **결자해지(結者解之) 엔진**은 기존 NotebookLM의 허술한 오디오+단일 이미지 수준을 완벽하게 찢어버리는 **시네마틱 숏폼 공장**입니다.

### 🌟 차별화 모듈
1. **100% 자가 검증 엔진 (Self-Correction)**
   * 스크립트 길이 분석(20-55초), 이미지-주제 매칭 확인, FFmpeg 렌더링 에러를 AI가 스스로 읽고 에러 없이 최종 렌더링될 때까지 스스로 교정합니다.
2. **무결점 백색소음(ASMR) 제너레이터**
   * 외부 사이트 차단(403/404) 우려가 있는 무료 BGM 크롤링을 전면 폐기하고, 오직 로컬의 FFmpeg 수식을 통해 심리적 안정을 주는 **Pink Noise**를 동적으로 합성해 저작권 위반 걱정을 완전히 날렸습니다.
3. **8K 미세 줌인 & 모바일 자막 믹싱**
   * 8K 이미지를 24프레임 부드러운 Zommpan 필터로 조각내고, 유튜브 숏폼 세로 UI에 딱 맞는 위치(MarginV=150)로 자막을 굽습니다.

<br>

## 📝 Paper-Wright (Dual-Track Research Orchestra)

**paper-wright**는 Antigravity와 Claude Code의 투트랙 병렬 연산을 통해 연구 논문 초안 생성부터 SCI급 심층 논문 고도화까지 자동화하는 최고 수준의 자동화 파이프라인(Skill)입니다.
- **Phase 1 (Antigravity):** 연구 주제에 대한 가설 스케치 및 1차 초안 고속 작성 (manuscript.md), 파이썬을 이용한 데이터 시각화 도출
- **Phase 2 (Claude Code):** 백그라운드에서 1차 초안을 넘겨받아 수학적 증명, 레퍼런스 확장 검증 및 엄밀한 학술 톤으로 개작하여 SCI급 논문 최종 완성 (manuscript_claude.md)

<br>

### 🛠️ 시작하기 (How to run)
루나 에이전트에게 이렇게 명령하세요:
> 💬 **"make-shorts-premium 스킬을 사용해서 유튜브 대박날 영상 하나 만들어봐!"**

---
> ⚠️ **보안 경고 (Security Note):** 
> 이 레포지토리에는 `.env`, `.json` 등 구글/유튜브 및 외부 서비스 API 키 파일이 **절대** 커밋되지 않도록 가장 강력한 수준의 `.gitignore`가 적용되어 있습니다. Local 환경에서만 KEY를 관리해야 합니다.
