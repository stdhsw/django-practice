# 3장: Django + PostgreSQL 블로그

PostgreSQL을 연결해 게시글 CRUD가 되는 블로그를 만든다.

## 환경 구성

### 1. PostgreSQL 실행 (Docker)

```bash
# PostgreSQL 컨테이너 실행 (DB 이름 blog, 사용자 postgres, 비밀번호 postgres, 포트 5432)
docker run -d --name ch03-postgres \
  -e POSTGRES_DB=blog \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres \
  -p 5432:5432 \
  postgres:17

# 컨테이너가 실행 중인지 확인
docker ps

# DB 접속 확인 (종료는 \q)
psql -h localhost -U postgres -d blog
```

### 2. Django 프로젝트 구성

`ch03/practice/`에서 아래 명령을 순서대로 실행한다.

```bash
# practice 디렉토리로 이동
cd ch03/practice

# uv 프로젝트 초기화 (pyproject.toml만 생성)
uv init --bare

# Django와 PostgreSQL 드라이버 설치
uv add django "psycopg[binary]"

# Django 프로젝트 생성
uv run django-admin startproject config .

# 블로그 앱 생성
uv run python manage.py startapp blog
```

### 3. DB 연결 설정

`config/settings.py`의 `DATABASES`를 아래처럼 바꾸고, `INSTALLED_APPS`에 `"blog"`를 추가한다.

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "blog",
        "USER": "postgres",
        "PASSWORD": "postgres",
        "HOST": "localhost",
        "PORT": "5432",
    }
}
```

### 4. 마이그레이션과 실행

```bash
# 모델 변경사항으로 마이그레이션 파일 생성
uv run python manage.py makemigrations

# 마이그레이션을 DB에 반영
uv run python manage.py migrate

# 관리자 계정 생성 (http://127.0.0.1:8000/admin 로그인용)
uv run python manage.py createsuperuser

# 개발 서버 실행
uv run python manage.py runserver
```

## 정리할 때

```bash
# 컨테이너 중지 (다음에 docker start ch03-postgres로 다시 실행)
docker stop ch03-postgres

# 컨테이너 삭제 (DB 데이터도 함께 사라짐)
docker rm ch03-postgres
```
