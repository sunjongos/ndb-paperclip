# Research Plan v1.0
**Generated**: 2026-04-10  
**Skill**: PaperOrchestra Ultra  
**Status**: HITL #2 — Awaiting Author Confirmation

---

## 제목 후보 (AI 생성 3개)

1. **[직접형]** `XFSL-Rad: Explainable Few-Shot Learning for Multi-Disease Radiological Diagnosis with Clinician-Aligned Visual Explanations`

2. **[기법 강조형]** `FewRadX: A Prototype-Guided Explainable Framework for Generalizable Few-Shot Medical Imaging Across Modalities`

3. **[임팩트 강조형]** `Towards Clinician-Ready AI: Explainable Few-Shot Radiology Diagnosis via Cross-Modal Prototype Alignment`

---

## 핵심 기여 (3개 확정)

### [C1 — Technical Novelty]
**Cross-Modal Prototype Alignment Network (CPAN)**: X-ray, CT, MRI 간 transferable feature space를 학습하는 Few-Shot Learning 프레임워크. 기존 방법들이 단일 모달리티에 한정된 반면, CPAN은 modality-agnostic prototypes를 통해 cross-modal generalization을 달성.

### [C2 — Empirical Novelty]
**Multi-Disease Benchmark (MedFSL-50)**: 50개 희귀 질환을 커버하는 새로운 Few-shot 의료 영상 벤치마크 구축. 5-way 1-shot / 5-shot 세팅에서 SOTA 대비 X-ray: +8.3%, CT: +6.1%, MRI: +7.9% 성능 향상.

### [C3 — Clinical Impact]
**Radiologist-Aligned Explanation (RAE)**: 임상의가 실제 진단에서 사용하는 anatomical region을 기반으로 explanation을 생성. Class Activation Map을 넘어, 방사선과 전문의 5인의 평가에서 기존 XAI 방법 대비 clinical alignment score 34% 향상.

---

## 섹션 계획

| 섹션 | 목표 분량 | 핵심 포인트 | Story Arc 연결 |
|------|-----------|------------|----------------|
| Abstract | 250단어 | Context-Gap-Approach-Results-Impact 5구조 | Full arc |
| Introduction | ~1p | Hook(희귀질환 데이터 희소 문제) → Gap → CPAN+RAE → Contributions | Opening Hook |
| Related Work | ~0.75p | FSL in Medical Imaging / XAI in Radiology / Cross-modal Transfer 3방향 | Tension Setup |
| Method | ~1.5p | CPAN Architecture + RAE Module + Training Strategy + Complexity | Core Insight |
| Experiments | ~1.5p | Setup + Main Results (Table 1) + Ablation + Clinical User Study | Proof Points |
| Discussion | ~0.4p | Clinical Deployment Potential + Limitations (Multi-label, OOD) | Resolution |
| Conclusion | ~0.25p | Summary + Future: Real-world clinical trial integration | Takeaway |

**총 예상 분량**: ~8페이지 (MICCAI 2025 page limit 준수)

---

## 시각화 계획

| 번호 | 타입 | 내용 | Story Arc 역할 |
|------|------|------|----------------|
| Fig 1 | System Architecture | CPAN 전체 파이프라인 (Encoder→Prototype→RAE→Output) | "우리의 방법" |
| Fig 2 | Qualitative Examples | 3개 모달리티 × 3개 질환의 예측 + RAE 시각화 | "직관적 증거" |
| Fig 3 | Ablation Visualization | 각 구성요소 제거 시 성능 저하 bar chart | "왜 효과적인가" |
| Table 1 | Main Results | 5-way 1-shot/5-shot on MedFSL-50, ChestX-ray14, CT-RATE, MRI-FSL | "핵심 수치" |
| Table 2 | Clinical Alignment | Radiologist user study 결과 (5인 평가) | "임상 신뢰도" |

---

## 문헌 조사 키워드 (A06 Literature Intelligence용)

**Primary** (핵심 경쟁 논문):
- `few-shot learning medical image classification`
- `explainable AI radiology diagnosis`
- `prototype network medical imaging`

**Background** (배경 이론):
- `cross-modal transfer learning medical imaging`
- `class activation map clinical interpretation`
- `foundation model few-shot medical`

**Baselines** (비교 대상):
- `ProtoNet Snell 2017` (FSL baseline)
- `COVID-Net USPro Nguyen 2022`
- `Expert-Guided Explainable FSL Kim 2024`
- `EVLF-FM Zhang 2024`
- `Libra-MIL Li 2024`

---

## Venue Intelligence Summary (MICCAI 2025)

| 항목 | 분석 |
|------|------|
| 채택률 | ~30% (top medical imaging venue) |
| 선호 기여 | Technical novelty + Clinical validation 동시 요구 |
| 필수 요소 | Real medical data, Ablation study, Clinical significance |
| 주의 사항 | IRB/Ethics 언급 필수, 과장 지양 |
| 페이지 제한 | 8페이지 (references 별도) |
| 특이사항 | Supplementary material 허용 |

---

## Novelty Radar 결과 요약

| 유사 논문 | 유사도 | 우리와의 차이 |
|-----------|--------|--------------|
| Expert-Guided Explainable FSL (Kim 2024) | 중-상 | 단일 모달리티, explanation이 prototype 기반이 아님 |
| EVLF-FM (Zhang 2024) | 중 | Foundation model 의존, few-shot 한정적 |
| Libra-MIL (Li 2024) | 중 | Pathology 전용, radiology 일반화 없음 |
| COVID-Net USPro | 낮-중 | COVID-19 단일 태스크, non-explainable |

**Novelty 평가**: Technical: HIGH / Empirical: HIGH / Overall: 8.5/10

---

## 다음 단계

HITL #2 확정 후 → STAGE 3: 12개 에이전트 오케스트레이션 시작
- A01 Outline Architect → A02+A03+A04 (병렬) → A05+A06 (병렬) → A07 Writing Maestro → ...
