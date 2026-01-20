---
description: Refactor Python code for better quality
argument-hint: [file-path]
allowed-tools: Bash(cat:*), Bash(python:*), Bash(pytest:*)
---

# 파이썬 코드 리팩토링: $ARGUMENTS
코드 품질과 가독성을 향상시키기 위해 파이썬 파일을 리팩토링합니다.

$ARGUMENTS가 비어 있는 경우:
전체 코드베이스를 리팩토링합니다.

## 단계

1. **파일 읽기:** `cat $ARGUMENTS`
2. ​​**코드 분석** 및 문제점 파악:
- 긴 함수(50줄 이상)
- 중복 코드
- 복잡한 중첩 루프
- 누락된 docstring
- 부적절한 변수 이름
- 매직 넘버

3. **개선된 버전 생성:** 다음을 포함합니다.
- 객체 지향적 접근 방식
- 명확한 함수 이름
- 중복 코드 추출
- 더 나은 변수 이름
- 타입 힌트
- 매직 넘버에 대한 상수 사용

4. **테스트 실행**을 통해 오류가 없는지 확인: `pytest tests/ -v`

5. **리팩토링 전후 비교**

## 리팩토링 체크리스트

함수 길이가 짧음(50줄 미만)
각 함수는 하나의 기능만 수행
좋은 변수 및 함수 이름
docstring 추가
타입 힌트 포함
중복 코드 없음
테스트 통과