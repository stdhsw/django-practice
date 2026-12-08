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
uv run python manage.py runserver
```

> 앱을 만든 뒤에는 `config/settings.py`의 `INSTALLED_APPS`에 `"calc"`를 추가한다.
