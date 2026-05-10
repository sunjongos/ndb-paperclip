---
description: Antigravity와 Claude Code의 투트랙 병렬 연산을 통해 초안 생성부터 SCI급 심층 논문 고도화까지 자동화하는 최고 수준의 연구 논문 작성 파이프라인.
---

# 📝 Paper-Wright (Dual-Track Research Orchestra)

이 워크플로우는 사용자의 지시를 받아 **Antigravity(빠른 지휘자)**와 **Claude Code(백그라운드 심층 추론기)**가 유기적으로 연계하여 SCI급 논문을 초고속, 고품질로 뽑아내는 절차입니다. 

## [전제 및 원칙]
* 이 워크플로우를 호출한 모델(Antigravity)은 1단계와 2단계를 스스로 관리하고 중재하는 Orchestrator 역할을 수행합니다.
* 중간중간 산출되는 시각화 결과나 HTML 페이지는 사용자가 요구하기 전에 반드시 `Start-Process` 등을 통해 **자동으로 팝업**시켜 화면에 띄웁니다.

---

## 🚀 Phase 1: 구조 스케치 및 초고속 시각화 (Antigravity 단독)

1. **사용자 발제 수신**: 사용자가 제공한 논문 주제, 기반 데이터, 목적 등을 분석합니다.
2. **초안 마크다운 작성**: `manuscript.md` 파일을 로컬 폴더에 생성하고 구조화된 목차와 가설을 빠르게 스케치하여 작성합니다.
3. **Data Visualization**: 논문에 필요한 도표(ROC 커브, 비교 표, 막대 차트 등)를 그리는 Python 코드를 작성하고 내부적으로 직접 실행하여 `result_plot.png` 등의 결과물을 저장한 뒤 마크다운에 임베딩합니다.
4. **1차 컴파일 및 팝업**: `manuscript.md`를 스타일링된 `manuscript.html`로 빠르게 컴파일한 후, 브라우저에 **강제로 띄워** 사용자에게 1차 초안을 시각적으로 보고합니다.

---

## 🦅 Phase 2: 심층 학술 딥 러닝 (Claude Code 백그라운드 호출)

1. **Prompt Template 참조**: `C:\Users\USER\OneDrive\바탕 화면\AIagent_antigravity\.agent\workflows\templates\claude_academic_prompt.txt` 파일의 경로를 확보합니다. (수학적 모델화, 학술적 엄밀성, 극한의 Peer Review 등의 지시사항 포함)
2. **명령어 조립 및 기동**: Antigravity는 터미널을 통해 아래 명령어로 백그라운드에서 `claude code` 에이전트를 기동시킵니다.
```bash
# turbo
claude "명령 프롬프트 텍스트(.txt 내용 직접 주입 또는 참조)를 기반으로 manuscript.md를 심층 개작하여 manuscript_claude.md 및 html로 저장하라. HITL 게이트는 모두 승인 처리할 것." --dangerously-skip-permissions
```
3. **사용자 진행 보고**: "빠른 1차 초안은 화면에 띄웠으며, 현재 백그라운드 터미널에서 Claude Code가 수식 추가 및 레퍼런스 확장을 위해 딥 러닝(심층 고도화) 단계에 돌입했습니다. 3~5분 소요됩니다." 라고 사용자에게 보고합니다.

---

## 🎯 Phase 3: 산출물 모니터링 및 자동 팝업

1. **상태 모니터링**: 백그라운드 명령 ID의 완료 상태를 `command_status`를 통해 모니터링하거나 주기적으로 확인합니다.
2. **최종 팝업 강제 시행**: 작업이 완료되어 `manuscript_claude.html`이 관측되는 즉시, 주저하지 말고 `Start-Process "경로\manuscript_claude.html"` 명령을 날려 화면에 최종 SCI급 논문을 띄워 올립니다.
3. **수고 인사**: 사용자에게 컴파일 종료를 알리고 다음 진행(PDF 변환, 데이터 보정 등)을 묻습니다.
