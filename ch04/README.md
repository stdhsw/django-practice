# 4장: Django + PostgreSQL + JWT 로그인

JWT로 회원가입, 로그인, 토큰 갱신, 인증이 필요한 API를 만든다.

## 환경 구성

### 1. PostgreSQL 실행 (Docker)

3장 컨테이너와 겹치지 않도록 포트를 5433으로 쓴다.

```bash
# PostgreSQL 컨테이너 실행 (DB 이름 auth, 포트 5433)
docker run -d --name ch04-postgres \
  -e POSTGRES_DB=auth \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres \
  -p 5433:5432 \
  postgres:17

# 컨테이너가 실행 중인지 확인
docker ps
```

### 2. Django 프로젝트 구성

`ch04/practice/`에서 아래 명령을 순서대로 실행한다.

```bash
# practice 디렉토리로 이동
cd ch04/practice

# uv 프로젝트 초기화 (pyproject.toml만 생성)
uv init --bare

# Django, PostgreSQL 드라이버, REST framework, JWT 라이브러리 설치
uv add django "psycopg[binary]" djangorestframework djangorestframework-simplejwt

# Django 프로젝트 생성
uv run django-admin startproject config .

# 회원 기능 앱 생성
uv run python manage.py startapp accounts
```

### 3. 설정

`config/settings.py`를 아래처럼 바꾼다.

```python
INSTALLED_APPS = [
    # ... 기본 앱들 ...
    "rest_framework",                # REST API
    "rest_framework_simplejwt",      # JWT
    "accounts",                      # 회원 앱
]

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "auth",
        "USER": "postgres",
        "PASSWORD": "postgres",
        "HOST": "localhost",
        "PORT": "5433",
    }
}

# API 요청은 기본적으로 JWT로 인증한다
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "rest_framework_simplejwt.authentication.JWTAuthentication",
    ),
}
```

### 4. 마이그레이션과 실행

```bash
# 마이그레이션을 DB에 반영
uv run python manage.py migrate

# 개발 서버 실행
uv run python manage.py runserver
```

## 정리할 때

```bash
# 컨테이너 중지
docker stop ch04-postgres

# 컨테이너 삭제 (DB 데이터도 함께 사라짐)
docker rm ch04-postgres
```
