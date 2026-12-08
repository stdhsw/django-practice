# 1장: Hello World

브라우저에 `Hello, World!`만 출력하는 가장 단순한 Django 프로젝트를 만든다.

## 환경 구성

`ch01/practice/`에서 아래 명령을 순서대로 실행한다.

```bash
# practice 디렉토리로 이동
cd ch01/practice

# uv 프로젝트 초기화 (pyproject.toml만 생성)
uv init --bare

# Django 설치 (.venv 가상환경이 자동으로 만들어짐)
uv add django

# 설치된 Django 버전 확인
uv run django-admin --version

# Django 프로젝트 생성 (끝의 '.'은 현재 디렉토리에 만든다는 뜻)
uv run django-admin startproject config .

# 앱 생성 (View 코드를 작성할 곳)
uv run python manage.py startapp hello

# 개발 서버 실행 후 http://127.0.0.1:8000 접속
uv run python manage.py runserver
```

> 앱을 만든 뒤에는 `config/settings.py`의 `INSTALLED_APPS`에 `"hello"`를 추가한다.

## 생성 후 구조

```
practice/
├── pyproject.toml   # 의존성 목록 (uv가 관리)
├── uv.lock          # 의존성 버전 고정 파일
├── .venv/           # 가상환경
├── manage.py        # Django 관리 명령 진입점
├── config/          # 프로젝트 설정 (settings.py, urls.py 등)
└── hello/           # 앱 (views.py, urls.py 등)
```

## example 실행

```bash
# example 디렉토리로 이동
cd ch01/example

# pyproject.toml / uv.lock 기준으로 가상환경과 패키지 설치
uv sync

# 개발 서버 실행
uv run python manage.py runserver
```

코드는 아래 순서로 읽으면 흐름을 따라가기 쉽다.

1. `config/settings.py` — `INSTALLED_APPS`에 `hello` 등록
2. `config/urls.py` — `include('hello.urls')`로 앱에 URL 위임
3. `hello/urls.py` — URL과 View 함수 연결
4. `hello/views.py` — `Hello, World!`를 돌려주는 View 함수

## 확인하기

서버를 띄운 상태에서 브라우저로 http://127.0.0.1:8000 에 접속하거나, 다른 터미널에서 curl로 확인한다.

```bash
# Hello, World! 가 출력되면 성공
curl http://127.0.0.1:8000/
```

> `runserver` 실행 시 나오는 "unapplied migration(s)" 경고는 DB 관련 내용이라 1장에서는 무시해도 된다.
