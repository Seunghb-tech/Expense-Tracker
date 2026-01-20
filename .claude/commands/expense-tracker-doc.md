---
description: Generate and maintain comprehensive documentaiton from code
argument-hint: [--api or --readme]
allowed-tools: Bash(ls:*), Bash(cat:*), Bash(test:*), Bash(grep:*), Bash(find:*)

---

코드에서 문서를 생성하고 구현과 동기화하여 관리합니다.

## 사용 예시

**기본 문서 생성:**
```
/expense-report-docs
```

**API 문서 생성:**
```
/expense-report-docs --api
```

**문서 적용 범위 확인:**
```
/expense-report-docs --check
```

**README 생성:**
```
/expense-report-docs --readme
```

**도움말 및 옵션:**
```
/expense-report-docs --help

## 구현

$ARGUMENTS에 "help" 또는 "--help"가 포함된 경우:
이 사용 정보를 표시하고 종료합니다.

$ARGUMENTS에서 문서 옵션(--generate, --api, --readme, --check 또는 특정 모듈/파일)을 파싱합니다.

## 1. 기존 문서 분석

기존 문서 확인:
!find . -name "*.md" | grep -v node_modules | head -20
!test -f README.md && echo "README exists" || echo "No README.md found"
!find . -name "*.py" -exec grep -l '"""' {} \; | wc -l

## 2. 문서 생성

인수와 프로젝트 유형에 따라 적절한 문서를 생성합니다.

Python 프로젝트의 경우, docstring을 추출합니다:
!python -c "import ast; import os; [print(f'{f}: {len([n for n in ast.walk(ast.parse(open(f).read())) if isinstance(n, ast.FunctionDef) and ast.get_docstring(n)])} documented functions') for f in os.listdir('.') if f.endswith('.py')]" 2>/dev/null

## 3. API 문서화

--api 플래그가 있는 경우 API 엔드포인트를 분석합니다.
!grep -r -E "@(app|router)\.(get|post|put|delete|patch)" . --include="*.py" 2>/dev/null | head -20

## 4. 문서화 범위 확인

문서화되지 않은 함수의 개수를 계산합니다.
!find . -name "*.py" -exec grep -E "^def |^class " {} \; | wc -l
!find `. -name "*.py" -exec grep -A1 -E "^def |^class " {} \; | grep '"""' | wc -l`

문서화 요구 사항을 단계별로 고려하고 다음을 수행하십시오.

1. 누락된 문서가 무엇인지 파악합니다.
2. 코드 분석을 기반으로 적절한 문서를 생성합니다.
3. 누락된 문서에 대한 템플릿을 만듭니다.
4. 필요한 경우 예제를 포함합니다.

다음 형식으로 문서를 생성하십시오.

README.md의 경우:
```markdown
# 프로젝트 이름

이 프로젝트의 기능에 대한 간략한 설명

## 설치

```bash
# package.json 또는 requirements.txt를 기반으로 한 설치 명령어
```

## 사용법

```python
# 주요 진입점을 기반으로 한 사용 예시
```

## API 참조

### [함수/클래스 이름]
[docstring 또는 코드에서 추론된 설명]

**매개변수:**
- `param_name` (유형): 설명

**반환값:**
- 유형: 설명

**예시:**
```python
# 사용 예시
```

## 기여하기

자세한 내용은 CONTRIBUTING.md를 참조하세요.

## 라이선스

[라이선스 정보]
```

API 문서:
```markdown
# API 문서

## 엔드포인트

### GET /endpoint
이 엔드포인트의 기능에 대한 설명입니다.

**매개변수:**
- `param` (쿼리/경로/본문): 설명

**응답:**
```json
{
"field": "example"
}
```

**예시:**
```bash
curl -X GET http://localhost:8000/endpoint
```
```
--check 플래그가 있는 경우, 문서화 범위 보고서를 생성합니다.
```
문서화 범위 보고서
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
전체 범위: X%

문서화됨 (X/Y)
──────────────────
✓ module.py: X/Y개의 함수
✓ api.py: X/Y개의 엔드포인트

문서 누락 (X/Y)
──────────────────────────────
✗ utils.py: functionName (X번째 줄)
✗ models.py: ClassName (X번째 줄)

빠른 수정
────────────
1. utils.py의 functionName에 docstring 추가
2. models.py의 ClassName에 문서화
3. /endpoint에 대한 API 문서 생성

📝 추가할 템플릿
────────────────
- README.md 섹션: 사용법, 예제
- API.md: 누락된 엔드포인트 문서
- CONTRIBUTING.md: 개발 환경 설정
```

--generate 플래그에 특정 파일을 지정하면 해당 파일에 대한 문서를 생성합니다.
--update 플래그를 사용하면 기존 문서를 코드 변경 사항에 맞게 업데이트합니다.


