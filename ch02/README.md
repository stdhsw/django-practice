# 2장: 사칙연산 API

덧셈, 뺄셈, 곱셈, 나눗셈을 수행하는 API를 만든다. DB는 사용하지 않는다.

## 환경 구성

`ch02/practice/`에서 아래 명령을 순서대로 실행한다.

```bash
# practice 디렉토리로 이동
cd ch02/practice

# uv 프로젝트 초기화 (pyproject.toml만 생성)
uv init --bare

# Django 설치 (.venv 가상환경이 자동으로 만들어짐)
uv add django

# Django 프로젝트 생성 (끝의 '.'은 현재 디렉토리에 만든다는 뜻)
uv run django-admin startproject config .

# 계산기 앱 생성
uv run python manage.py startapp calc

# 개발 서버 실행 후 http://127.0.0.1:8000 접속
uv run python manage.py runserver 8000
```

## 만들 API

| 연산 | 주소 | 예시 응답 |
|---|---|---|
| 덧셈 | `/api/add/?a=1&b=2` | `{"a": 1.0, "b": 2.0, "result": 3.0}` |
| 뺄셈 | `/api/sub/?a=5&b=2` | `{"a": 5.0, "b": 2.0, "result": 3.0}` |
| 곱셈 | `/api/mul/?a=3&b=4` | `{"a": 3.0, "b": 4.0, "result": 12.0}` |
| 나눗셈 | `/api/div/?a=8&b=2` | `{"a": 8.0, "b": 2.0, "result": 4.0}` |

잘못된 요청은 400 상태 코드로 에러를 돌려준다.

| 상황 | 예시 | 응답 |
|---|---|---|
| 숫자가 아님 | `/api/add/?a=abc&b=2` | `{"error": "a and b must be numbers"}` |
| 값이 빠짐 | `/api/add/?a=1` | `{"error": "a and b must be numbers"}` |
| 0으로 나눔 | `/api/div/?a=1&b=0` | `{"error": "cannot divide by zero"}` |

## 작업할 파일

환경 구성이 끝나면 아래 4개 파일을 순서대로 작업한다.

| 순서 | 구분 | 파일 | 할 일 |
|---|---|---|---|
| 1 | 수정 | `config/settings.py` | `INSTALLED_APPS`에 `'calc'` 추가 |
| 2 | 수정 | `calc/views.py` | 숫자를 읽는 `get_numbers`, 에러 응답 `bad_request`, 연산 함수 4개(`add`, `subtract`, `multiply`, `divide`) 작성 |
| 3 | 생성 | `calc/urls.py` | `add/`, `sub/`, `mul/`, `div/`를 각 View 함수와 연결 |
| 4 | 수정 | `config/urls.py` | `path('api/', include('calc.urls'))` 추가 |

**이 순서인 이유**: 1장과 같다. 연결되는 쪽(View)을 먼저 만들고 연결하는 쪽(URL)을 나중에 만든다.

**views.py는 이 순서로 작성하면 쉽다**
1. `add` 하나만 먼저 만들어 정상 응답을 확인한다.
2. 숫자가 아닌 값이 오면 어떻게 되는지 확인하고, `try`/`except`로 400 응답을 만든다.
3. 숫자를 읽는 코드와 에러 응답을 `get_numbers`, `bad_request` 함수로 뺀다.
4. 나머지 세 연산을 만들고, `divide`에 0으로 나누기 검사를 넣는다.

나머지 파일(`manage.py`, `asgi.py`, `wsgi.py`, `admin.py`, `apps.py`, `models.py`, `tests.py`, `__init__.py`)은 자동 생성된 그대로 둔다.

## 1장과 달라진 점

- **URL 앞부분(prefix)**: `config/urls.py`에서 `'api/'` 아래로 `include`한다. `calc/urls.py`의 `'add/'`와 이어 붙어 `/api/add/`가 된다.
- **쿼리 파라미터**: `request.GET['a']`로 `?a=1`의 값을 읽는다. 값은 항상 문자열이라 `float()`로 바꿔야 한다.
- **JSON 응답**: `HttpResponse` 대신 `JsonResponse`에 dict를 넘긴다.
- **상태 코드**: 잘못된 요청에는 `JsonResponse(..., status=400)`으로 400을 돌려준다.

## example 실행

```bash
# example 디렉토리로 이동
cd ch02/example

# pyproject.toml / uv.lock 기준으로 가상환경과 패키지 설치
uv sync

# practice와 겹치지 않도록 8001 포트로 실행
uv run python manage.py runserver 8001
```

## 확인하기

서버를 띄운 상태에서 브라우저로 접속하거나, 다른 터미널에서 curl로 확인한다. (example은 8001 포트)

```bash
# 정상 계산
curl "http://127.0.0.1:8000/api/add/?a=1&b=2"
curl "http://127.0.0.1:8000/api/sub/?a=5&b=2"
curl "http://127.0.0.1:8000/api/mul/?a=3&b=4"
curl "http://127.0.0.1:8000/api/div/?a=8&b=2"

# 에러 처리 (-i 를 붙이면 400 상태 코드도 보인다)
curl -i "http://127.0.0.1:8000/api/add/?a=abc&b=2"
curl -i "http://127.0.0.1:8000/api/div/?a=1&b=0"
```

> 주소에 `&`가 있으므로 curl에서는 꼭 따옴표로 감싼다. 따옴표가 없으면 셸이 `&`를 다른 뜻으로 해석한다.

> 에러 메시지를 영어로 쓴 이유: `JsonResponse`는 한글을 `숫자`처럼 바꿔서 출력하기 때문에 curl로 볼 때 읽기 어렵다.
