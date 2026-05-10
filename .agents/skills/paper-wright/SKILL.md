---
name: paper-wright
description: Antigravity와 Claude Code의 투트랙 병렬 처리 시스템. Antigravity의 paper-orchestra로 초기 논문을 구축하고, 이를 초안 삼아 Claude Code의 paper-orchestra를 호출하여 보다 정교한 SCI급 심층 논문으로 고도화하는 자동화 파이프라인입니다.
---

# Paper-Wright (Dual-Track Research Orchestra)

이 스킬은 Antigravity의 신속한 초안 기획력과 Claude Code의 심층 학술 딥 러닝 능력을 결합하여 완성도 높은 SCI급 논문을 완전히 자동화하여 작성하는 투트랙(Two-Track) 논문 작성 시스템입니다.

## 🎯 When to Use
사용자가 "paper-wright"를 호출하거나, "Antigravity와 Claude Code를 연계하여 SCI급 논문을 작성하라"고 지시할 때 이 스킬을 가동합니다.

## 🦅 투트랙 파이프라인 작동 절차 (Dual-Track Pipeline)

이 스킬을 실행할 때 당신(Antigravity)은 아래와 같은 단계로 프로세스를 지휘(Orchestration)합니다.

### Phase 1: 기반 구축 및 초고속 시각화 (Antigravity 'paper-orchestra' 가동)
1. **내부 paper-orchestra 스킬 실행**: Antigravity가 본인의 `paper-orchestra` 스킬 프로토콜을 백그라운드 지식으로 참조하여, 사용자가 제시한 주제에 대한 가설 설정, 문헌 검색, 그리고 `manuscript.md` (1차 초안)를 작성합니다.
2. **데이터 시각화**: 1차 초안에 필요한 그래프(예: ROC, Bar chart 등)를 작성하는 파이썬 코드를 로컬에서 실행하고, 이미지(`result_plot.png`)를 확보하여 마크다운 파일에 임베딩합니다.
3. **1차 팝업 (강제)**: 작성된 `manuscript.md`를 스타일링된 `manuscript.html`로 빠르게 생성한 뒤, 주저하지 말고 PowerShell(`Start-Process "경로\manuscript.html"`) 등을 이용해 강제로 화면에 띄워 사용자에게 보고합니다.

### Phase 2: 심층 학술 딥 러닝 (Claude Code 백그라운드 호출)
1. 1차 초안이 완성되면, 곧바로 터미널을 통해 백그라운드에서 `claude code`를 호출합니다.
2. 아래 명령 구조를 참조하여, Claude Code 환경의 `paper-orchestra` 또는 심층 분석 스킬이 가동되도록 강제 지시합니다.
   ```bash
   # turbo-all
   claude "/paper-orchestra 스킬을 가동하여 현재 작업 폴더의 manuscript.md를 심층 개작 및 업그레이드 하라. 수학적 증명 고도화, Reference의 확장 검증, 엄밀한 학술적 문체(SCI급) 적용을 거쳐 manuscript_claude.md 및 manuscript_claude.html 로 최종 산출물을 내놓아라." --dangerously-skip-permissions
   ```
3. 사용자에게 다음 메시지를 전달합니다: 
   > "🔥 Antigravity의 1차 초안 작성이 완료되어 화면에 띄웠습니다. 지금부터 백그라운드에서 Claude Code가 투입되어 해당 초안을 SCI급으로 극한까지 고도화하는 Phase 2 작업이 시작되었습니다. 결과를 기다려주세요."

### Phase 3: 산출물 모니터링 및 최종 피드백
1. `command_status`를 통해 백그라운드에서 실행 중인 Claude 명령 ID를 집중 모니터링합니다.
2. Claude Code의 명령이 완전히 Done 상태가 되고 폴더 내에 `manuscript_claude.html`이 나타나면 이를 감지합니다.
3. **최종 팝업 강제 시행**: 작업이 완료되는 즉시 `Start-Process "경로\manuscript_claude.html"`를 실행하여 완성된 SCI 논문을 화면에 띄웁니다.
4. 사용자에게 최종 리뷰를 요청하며 임무를 마칩니다.
