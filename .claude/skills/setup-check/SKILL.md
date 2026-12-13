---
name: setup-check
description: 이 프로젝트의 CLAUDE.md와 .claude/ 구성을 점검하고 개선 목록을 보고한다.
disable-model-invocation: true
---

# /setup-check — 운영 구조 점검

1. 루트 `CLAUDE.md`가 있는지, 목적·폴더 구조·금지 사항·검증 명령 4가지가 들어 있는지 본다.
2. `.claude/skills/` 아래 각 `SKILL.md`에 `name`과 `description`이 채워져 있는지 본다.
3. 직접 부르는 반복 작업은 `disable-model-invocation: true`가 있는지 본다.
4. `.claude/commands/`에 옛 커맨드 파일이 남아 있으면 `.claude/skills/{이름}/SKILL.md`로 옮길 목록을 만든다.
5. 저장소에 비밀값(키, 토큰, 계좌번호)이 들어간 파일이 없는지 찾는다. 찾으면 값은 출력하지 않고 파일 경로만 알린다.
6. 개선 목록을 보여주고, 사용자가 좋다고 하면 적용한 뒤 결과를 보고한다.
