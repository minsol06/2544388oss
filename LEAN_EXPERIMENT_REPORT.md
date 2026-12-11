# 13주차 Lean Startup 실험 운영 문서

## 1. 사용자 시나리오 및 10명 페르소나 피드백 설계
- **시나리오:** 사용자가 초기 화면에서 핵심 기능(대시보드/필터/내보내기)에 진입해 작업을 완료하는 흐름을 평가합니다.
- **페르소나 구성(10명):** 대학생 개발자, 초보 마케터, 데이터 분석가, 스타트업 PM, 보안/QA 엔지니어, 콘텐츠 기획자, 프리랜서 디자이너, 운영 매니저, 백엔드 개발자, 비전공 신입사원 등 각기 다른 패턴을 가진 10명의 피드백을 수집합니다.

## 2. Feature Flag 기반 2주 A/B 테스트 및 핵심 지표
- **실험 기간:** 2주(14일)
- **비교 그룹:** `variant_a`(기존 기본 플래그 상태) vs `variant_b`(신규 경험 플래그 활성화 상태)
- **핵심 측정 지표:** 일별 활성 사용자 수, 시나리오 완료 전환율(`conversion_rate`), 페르소나 만족도 점수

## 3. 실험 데이터 및 산출물 위치
- `lean_experiment.py`: 시나리오 평가, 10명 페르소나 피드백 생성, 2주 A/B 테스트 지표 산출 스크립트
- `experiment-data/lean-experiment-results.json`: 페르소나 10명 피드백 및 2주 지표 통합 데이터
- `experiment-data/two-week-ab-metrics.csv`: 14일 차트/분석용 지표 데이터
- GitHub Actions `Lean Startup Experiment` 아티팩트(`lean-experiment-artifacts`)에서도 내려받을 수 있습니다.
