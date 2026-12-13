---
name: cloudflare-dev
description: Cloudflare Developer Platform(Workers, KV, D1, R2, wrangler) 작업을 맡을 때 쓰는 매뉴얼. 배포·바인딩·비밀값·무료 한도를 다룰 때 사용.
---

# Cloudflare Developer Platform 작업 매뉴얼

확인일: 2026-12-06 (공식 문서 developers.cloudflare.com 검색 결과 기준). 한도·요금은 자주 바뀌니 숫자를 쓰기 전에 아래 링크로 다시 확인한다.

## 서비스 한 줄 정리
- Workers — 서버리스 코드 실행. Pages Functions도 같은 계열.
- KV — 키-값 저장소 (Workers KV).
- D1 — SQL 데이터베이스.
- R2 — 객체(파일) 저장소. 송신(egress) 요금 없음.

## 무료 플랜 한도 (확인일 기준, 반드시 재확인)
- Workers: 하루 10만 요청(UTC 자정 초기화), 호출당 CPU 10ms, 호출당 서브리퀘스트 50개.
- KV: 하루 읽기 10만 / 쓰기 1천, 저장 1GB.
- D1: 하루 읽은 행 500만 / 쓴 행 10만, 총 저장 5GB, DB당 최대 500MB, DB 10개.
- R2: 월 저장 10GB-month, Class A 100만 / Class B 1,000만 회.
- Pages 한도(빌드 횟수 등)는 확인 못 함 → 쓰기 전에 Pages 문서 확인.

## 자주 쓰는 wrangler 명령 (문서에서 확인된 것만)
- `npx wrangler dev` — 로컬 개발 서버
- `npx wrangler deploy` — 배포 (환경별: `-e=<환경>`)
- `npx wrangler secret put <이름>` — 비밀값 등록(값은 프롬프트로 입력). 즉시 새 버전이 배포됨.
- `npx wrangler d1 create <이름>` — D1 생성 (`--update-config`로 바인딩 자동 기록)
- 로컬 비밀값은 설정 파일 옆 `.dev.vars` 또는 `.env`에 둔다.

## 작업 규칙
- 배포(`deploy`)·비밀값 등록·계정 변경은 사용자 승인 후에만 실행한다. 승인 전에는 명령 목록만 보여주고 멈춘다.
- API 토큰·계정 ID는 화면에 출력하거나 저장하지 않는다. `.dev.vars`, `.env`는 커밋하지 않는다.
- 문서에서 확인 못 한 명령·옵션은 쓰지 않는다. 모르면 먼저 검색한다.

## 출처
- https://developers.cloudflare.com/workers/platform/limits/
- https://developers.cloudflare.com/workers/platform/pricing/
- https://developers.cloudflare.com/kv/platform/limits/
- https://developers.cloudflare.com/d1/platform/limits/
- https://developers.cloudflare.com/d1/wrangler-commands/
- https://developers.cloudflare.com/workers/configuration/secrets/
