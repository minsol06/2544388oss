# 멀티 플랫폼 배포 자동화 전략 (10주차)

## 1. 프론트엔드 자동 배포 및 PR 프리뷰
- **배포 대상:** GitHub Pages (`https://minsol06.github.io/2544388oss/`)
- **동작 방식:** `main` 브랜치 `push` 시 정적 산출물(`_site`)을 빌드해 GitHub Pages에 자동 배포하고, `pull_request` 시 프리뷰 정보 코멘트를 남깁니다.

## 2. Docker 기반 배포 파이프라인 전략
1. **빌드 및 태그:** `Dockerfile` 기반으로 이미지를 빌드하고 커밋 SHA 태그와 `latest` 태그를 부여해 `ghcr.io/minsol06/2544388oss`에 푸시합니다.
2. **단계적 반영:** 검증된 이미지를 대상으로 배포를 수행하며, 헬스체크 실패 시 이전 안정 태그로 즉시 롤백합니다.

## 3. 서버리스/컨테이너 배포 자동화 및 헬스체크/모니터링
- `.github/workflows/platform-deploy-healthcheck.yml` 워크플로우를 통해 배포 자동화 시뮬레이션 및 주기적/배포 후 HTTP 헬스체크(`curl -f`)와 상태 리포트 아티팩트를 생성합니다.
