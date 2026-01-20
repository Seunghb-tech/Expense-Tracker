---
description: Quick git commit workflow
allowed-tools: Bash(git:*), Bash(pytest:*)
---

# 빠른 커밋

1. 코드 리팩토링
2. 테스트 실행: `pytest -v`
3. README.md 업데이트
4. 테스트 통과 시:
   - 상태 확인: `git status`
   - 전체 스테이징: `git add .`
   - 커밋 메시지 입력 요청
   - 커밋: `git commit -m "{message}"`
   - 푸시: `git push`
5. 완료!
