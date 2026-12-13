# iruja-claude-kit

클로드 코드 · 안티그래비티 운영 구조 기본 틀.

- `CLAUDE.md` — Claude가 매번 먼저 읽는 규칙
- `ANTIGRAVITY.md` — 안티그래비티·클로드·피클 공통 규칙(목적, 금지 사항, 폴더 구조)
- `AGENTS.md` — 안티그래비티가 자동으로 읽는 안내(Antigravity는 `AGENTS.md`·`GEMINI.md`·`.agents/`를 읽는다)
- `.claude/skills/` — 업무 매뉴얼(자동 호출)과 `/명령어`(수동 호출)

다른 프로젝트에 쓰려면 세 `.md` 파일과 `.claude/` 폴더를 그 프로젝트 루트에 복사하고,
`CLAUDE.md`·`ANTIGRAVITY.md`의 목적·폴더 구조·검증 명령을 그 프로젝트에 맞게 고친다.
안티그래비티에서 같은 스킬을 쓰려면 `.claude/skills/`를 `.agents/skills/`로 복사한다.
