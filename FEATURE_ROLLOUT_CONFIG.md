# Feature Flags & A/B 테스트 롤아웃 설정 (11주차)

## 1. Feature Flag 설정 (3개)
| 플래그 이름 | 환경 변수 | 기본값 | 대상 사용자(`FF_TARGET_USERS`) 오버라이드 |
| :--- | :--- | :--- | :--- |
| `new_dashboard_ui` | `FF_NEW_DASHBOARD_UI` | `true` | 대상 사용자 지정 시 `true` |
| `beta_export_csv` | `FF_BETA_EXPORT_CSV` | `false` | 대상 사용자 지정 시 `true` |
| `ai_assistant_panel` | `FF_AI_ASSISTANT_PANEL` | `true` | 대상 사용자 지정 시 `true` |

## 2. A/B 테스트 구성 (2개 Variant)
- **실험 키:** `onboarding_flow_ab`
- **Variants:** `variant_a`, `variant_b`
- **할당 일관성:** `sha256(experiment_name:user_id)` 기반으로 동일 사용자는 항상 동일한 variant에 배정됩니다.
- **이벤트 추적:** 노출(`ab_exposure`) 및 행동(`cta_clicked`) 이벤트를 사용자 ID, variant, 타임스탬프와 함께 기록합니다.

## 3. 실험 로그 확인 위치
- GitHub Actions `Feature Flags and AB Test` 워크플로우 실행 결과의 **`ab-test-experiment-logs` 아티팩트** 또는 실행 로그에서 JSON 형태로 확인할 수 있습니다.
