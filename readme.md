# AI-Designed HDAC3 De Novo Binder Analysis for *MECP2* Reactivation

본 저장소는 불활성 X염색체(Xi) 내 정상 *MECP2* 대립유전자 재활성화를 위해 AI 구조 설계 파이프라인(RFdiffusion3 → ProteinMPNN → AlphaFold3)으로 도출한 **초소형 HDAC3 표적 결합 단백질(70–100 aa)** 후보군의 PRODIGY 결합 친화도 분석 및 시각화 코드를 포함합니다.

## Repository Contents
- `prodigy_binder_results.csv`: 6개 설계 후보(`binder_1` ~ `binder_6`)의 PRODIGY 예측 결과(37.0°C 기준 ΔG, Kd, Intermolecular Contacts)
- `analyze_binder.py`: 후보군 ΔG 비교, IC–ΔG 상관관계 분석, 1:1 평형 결합 등온선 시뮬레이션 그래프 생성 스크립트
- `binder_analysis_summary.png`: 보고서 첨부용 3패널 분석 결과 시각화 이미지

## Key Result
- **Top Candidate:** `binder_4` (ΔG = **-14.6 kcal/mol**, Kd = **4.70e-11 M / 0.05 nM**, IC = **125**)
- **Correlation:** Pearson *r* = **-0.98** (계면 접촉 수와 결합 자유 에너지 간 강한 음의 상관관계)