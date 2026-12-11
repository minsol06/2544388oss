import hashlib
import json
import os
from datetime import datetime, timezone
from typing import Dict, List


class FeatureFlagManager:
    def __init__(self, target_users: List[str] | None = None) -> None:
        self.flags: Dict[str, bool] = {
            "new_dashboard_ui": self._parse_env_bool("FF_NEW_DASHBOARD_UI", default=True),
            "beta_export_csv": self._parse_env_bool("FF_BETA_EXPORT_CSV", default=False),
            "ai_assistant_panel": self._parse_env_bool("FF_AI_ASSISTANT_PANEL", default=True),
        }
        env_targets = os.getenv("FF_TARGET_USERS", "")
        if env_targets.strip():
            self.target_users = {u.strip() for u in env_targets.split(",") if u.strip()}
        else:
            self.target_users = set(target_users or ["minsol06", "qa_tester_01"])

    @staticmethod
    def _parse_env_bool(name: str, default: bool) -> bool:
        raw = os.getenv(name)
        if raw is None:
            return default
        return raw.strip().lower() in {"1", "true", "yes", "on"}

    def is_enabled(self, flag_name: str, user_id: str) -> bool:
        if flag_name not in self.flags:
            raise KeyError(f"Unknown feature flag: {flag_name}")
        # 대상 사용자 목록에 포함되면 활성화, 아니면 환경 변수 기본값 따름
        if user_id in self.target_users:
            return True
        return self.flags[flag_name]

    def assign_ab_variant(self, experiment_name: str, user_id: str) -> str:
        # 사용자 ID + 실험명 해시로 일관된 A/B variant(2개) 배정
        digest = hashlib.sha256(f"{experiment_name}:{user_id}".encode("utf-8")).hexdigest()
        bucket = int(digest[:8], 16) % 2
        return "variant_a" if bucket == 0 else "variant_b"

    def track_event(self, event_name: str, user_id: str, experiment_name: str, variant: str) -> Dict[str, str]:
        return {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "event": event_name,
            "user_id": user_id,
            "experiment": experiment_name,
            "variant": variant,
        }


def run_demo() -> List[Dict[str, object]]:
    manager = FeatureFlagManager()
    users = ["minsol06", "user_101", "user_102", "qa_tester_01"]
    experiment_name = "onboarding_flow_ab"
    results: List[Dict[str, object]] = []

    for user in users:
        flag_states = {
            flag: manager.is_enabled(flag, user)
            for flag in ["new_dashboard_ui", "beta_export_csv", "ai_assistant_panel"]
        }
        # 동일 사용자 재호출 시 variant 일관성 검증
        first_variant = manager.assign_ab_variant(experiment_name, user)
        second_variant = manager.assign_ab_variant(experiment_name, user)
        assert first_variant == second_variant, f"Variant mismatch for {user}"

        exposure_event = manager.track_event("ab_exposure", user, experiment_name, first_variant)
        click_event = manager.track_event("cta_clicked", user, experiment_name, first_variant)

        results.append(
            {
                "user_id": user,
                "flags": flag_states,
                "variant": first_variant,
                "consistent": first_variant == second_variant,
                "events": [exposure_event, click_event],
            }
        )

    return results


if __name__ == "__main__":
    output = run_demo()
    os.makedirs("experiment-logs", exist_ok=True)
    log_path = os.path.join("experiment-logs", "ab-test-log.json")
    with open(log_path, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
    print(json.dumps(output, ensure_ascii=False, indent=2))
