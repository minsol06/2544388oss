import csv
import hashlib
import json
import os
from datetime import datetime, timedelta, timezone
from typing import Dict, List


PERSONAS: List[Dict[str, str]] = [
    {"id": "p01", "name": "지훈", "role": "대학생 개발자", "pattern": "빠른 단축키와 코드형 설정을 선호하고 실수 복구 속도를 중시함"},
    {"id": "p02", "name": "서연", "role": "초보 마케터", "pattern": "직관적인 UI 안내와 템플릿 없이는 기능을 놓치기 쉬움"},
    {"id": "p03", "name": "민준", "role": "데이터 분석가", "pattern": "CSV 내보내기 정확도와 대량 데이터 처리 속도에 민감함"},
    {"id": "p04", "name": "유진", "role": "스타트업 PM", "pattern": "핵심 지표 요약과 실험 결과 비교 가독성을 최우선으로 봄"},
    {"id": "p05", "name": "현우", "role": "보안/QA 엔지니어", "pattern": "예외 입력과 권한 경계, 에러 메시지 명확성을 꼼꼼히 검증함"},
    {"id": "p06", "name": "수아", "role": "콘텐츠 기획자", "pattern": "AI 요약 보조 기능의 톤앤매너와 수정 편의성을 중요하게 봄"},
    {"id": "p07", "name": "도윤", "role": "프리랜서 디자이너", "pattern": "시각적 계층 구조와 여백, 모바일/좁은 화면 반응성을 평가함"},
    {"id": "p08", "name": "채원", "role": "운영 매니저", "pattern": "반복 업무 자동화와 팀원 공유용 리포트 포맷을 선호함"},
    {"id": "p09", "name": "태민", "role": "백엔드 개발자", "pattern": "지연 시간(Latency)과 일관된 상태 전이, 로그 추적을 중시함"},
    {"id": "p10", "name": "하은", "role": "비전공 신입사원", "pattern": "전문 용어가 적은 쉬운 설명과 단계별 가이드를 필요로 함"},
]


def evaluate_user_scenario(persona: Dict[str, str], flag_enabled: bool) -> Dict[str, object]:
    """사용자 시나리오 기반 기능 평가 및 피드백 생성."""
    base_score = 4.4 if flag_enabled else 3.6
    score = round(min(5.0, max(1.0, base_score)), 1)
    if flag_enabled:
        comment = (
            f"[{persona['role']}] {persona['pattern']} 관점에서 신규 플래그 활성화 시 "
            f"핵심 작업 흐름이 더 빨라졌고 안내가 명확함."
        )
    else:
        comment = (
            f"[{persona['role']}] {persona['pattern']} 관점에서 기본 화면에서는 "
            f"추가 탐색 단계가 필요해 개선 여지가 있음."
        )
    return {
        "persona_id": persona["id"],
        "name": persona["name"],
        "role": persona["role"],
        "pattern": persona["pattern"],
        "flag_new_flow_enabled": flag_enabled,
        "satisfaction_score": score,
        "feedback": comment,
    }


def assign_variant(user_id: str) -> str:
    digest = hashlib.sha256(f"lean_13w_ab:{user_id}".encode("utf-8")).hexdigest()
    return "variant_a" if int(digest[:8], 16) % 2 == 0 else "variant_b"


def simulate_two_week_ab_test() -> List[Dict[str, object]]:
    """Feature Flag 기반 2주(14일) A/B 테스트 핵심 지표 시뮬레이션."""
    start_date = datetime(2026, 12, 1, tzinfo=timezone.utc)
    daily_metrics: List[Dict[str, object]] = []

    for day_idx in range(14):
        current_day = (start_date + timedelta(days=day_idx)).strftime("%Y-%m-%d")
        # 2주간 점진적 학습 효과 반영
        a_conv = round(0.18 + (day_idx * 0.002), 4)
        b_conv = round(0.24 + (day_idx * 0.004), 4)
        daily_metrics.append(
            {
                "day": day_idx + 1,
                "date": current_day,
                "variant_a_flag": False,
                "variant_a_active_users": 50 + (day_idx % 5) * 2,
                "variant_a_conversion_rate": a_conv,
                "variant_b_flag": True,
                "variant_b_active_users": 50 + ((day_idx + 2) % 5) * 2,
                "variant_b_conversion_rate": b_conv,
            }
        )

    return daily_metrics


def main() -> None:
    os.makedirs("experiment-data", exist_ok=True)

    persona_results: List[Dict[str, object]] = []
    for idx, persona in enumerate(PERSONAS):
        variant = assign_variant(persona["id"])
        flag_enabled = variant == "variant_b" if idx < 8 else (idx % 2 == 0)
        evaluation = evaluate_user_scenario(persona, flag_enabled)
        evaluation["assigned_variant"] = variant
        persona_results.append(evaluation)

    ab_series = simulate_two_week_ab_test()

    summary = {
        "experiment_week": "13주차 Lean Startup 실험 운영",
        "persona_count": len(persona_results),
        "ab_duration_days": len(ab_series),
        "avg_conversion_variant_a": round(
            sum(row["variant_a_conversion_rate"] for row in ab_series) / len(ab_series), 4
        ),
        "avg_conversion_variant_b": round(
            sum(row["variant_b_conversion_rate"] for row in ab_series) / len(ab_series), 4
        ),
        "persona_feedbacks": persona_results,
        "two_week_ab_metrics": ab_series,
    }

    json_path = os.path.join("experiment-data", "lean-experiment-results.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    csv_path = os.path.join("experiment-data", "two-week-ab-metrics.csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(ab_series[0].keys()))
        writer.writeheader()
        writer.writerows(ab_series)

    print(
        json.dumps(
            {
                "status": "ok",
                "persona_count": len(persona_results),
                "avg_conversion_variant_a": summary["avg_conversion_variant_a"],
                "avg_conversion_variant_b": summary["avg_conversion_variant_b"],
                "generated_files": [json_path, csv_path],
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
