# Django 명령어 정리

이 저장소에서는 uv로 환경을 관리하므로 모든 명령 앞에 `uv run`을 붙인다.
`uv run`은 그 디렉토리의 `.venv` 가상환경 안에서 명령을 실행해 준다.

```bash
# 형식
uv run python manage.py <명령> [옵션]
```

## django-admin 과 manage.py

| 명령 | 언제 쓰나 |
|---|---|
| `django-admin` | 프로젝트가 아직 없을 때. 프로젝트를 처음 만들 때만 쓴다. |
| `python manage.py` | 프로젝트를 만든 뒤 모든 작업. `config/settings.py`를 자동으로 읽어 이 프로젝트 기준으로 동작한다. |

## 프로젝트와 앱 만들기

```bash
# 현재 디렉토리에 config 라는 프로젝트 생성 (끝의 '.'이 없으면 config/config/ 처럼 한 단계 더 생긴다)
uv run django-admin startproject config .

# hello 라는 앱 생성 (만든 뒤 settings.py 의 INSTALLED_APPS 에 등록해야 한다)
uv run python manage.py startapp hello
```

## 개발 서버

```bash
# 기본 실행 (http://127.0.0.1:8000)
uv run python manage.py runserver

# 포트 지정 (이 저장소는 practice 8000, example 8001)
uv run python manage.py runserver 8001

# 같은 네트워크의 다른 기기에서도 접속 가능하게 실행
uv run python manage.py runserver 0.0.0.0:8000

# 코드가 바뀌어도 자동으로 다시 시작하지 않게 실행
uv run python manage.py runserver --noreload
```

서버는 `Ctrl+C`로 끈다.

## 데이터베이스 (3장부터)

```bash
# models.py 의 변경 내용을 보고 마이그레이션 파일(설계도) 생성
uv run python manage.py makemigrations

# 마이그레이션 파일을 실제 DB 에 적용 (테이블 생성/변경)
uv run python manage.py migrate

# 마이그레이션 목록과 적용 여부 확인 ([X] 는 적용됨)
uv run python manage.py showmigrations

# 마이그레이션이 실제로 실행할 SQL 보기 (blog 앱의 0001 번 마이그레이션)
uv run python manage.py sqlmigrate blog 0001

# settings.py 의 DB 에 psql 같은 DB 클라이언트로 접속
uv run python manage.py dbshell
```

**순서**: `models.py` 수정 → `makemigrations` → `migrate`.
`makemigrations`는 파일만 만들고, DB는 `migrate`를 해야 바뀐다.

> 1장, 2장에서 runserver 를 하면 "You have 18 unapplied migration(s)" 경고가 나온다.
> Django 기본 앱(admin, auth 등)의 테이블이 아직 없다는 뜻이고, DB 를 쓰지 않는 장에서는 무시해도 된다.

## 관리자 (3장부터)

```bash
# /admin/ 에 로그인할 관리자 계정 생성 (먼저 migrate 가 되어 있어야 한다)
uv run python manage.py createsuperuser

# 사용자 비밀번호 변경
uv run python manage.py changepassword <사용자이름>
```

## 확인과 테스트

```bash
# 설정이나 코드에 문제가 없는지 검사 (서버를 띄우지 않고 확인)
uv run python manage.py check

# 모든 앱의 tests.py 실행
uv run python manage.py test

# 특정 앱의 테스트만 실행
uv run python manage.py test calc

# Django 설정이 적용된 파이썬 대화형 셸 (모델을 직접 조회해 볼 때 유용)
uv run python manage.py shell
```

## 도움말

```bash
# 쓸 수 있는 명령 목록
uv run python manage.py help

# 특정 명령의 옵션 보기
uv run python manage.py help runserver

# 설치된 Django 버전 확인
uv run python -m django --version
```

## 그 밖의 명령

이 저장소의 실습에서는 쓰지 않지만 알아 두면 좋은 명령이다.

### 데이터 다루기

```bash
# blog 앱의 DB 데이터를 JSON 파일로 내보내기
uv run python manage.py dumpdata blog > blog.json

# dumpdata 로 내보낸 파일(fixture)을 DB 에 넣기
uv run python manage.py loaddata blog.json

# 테이블은 두고 데이터만 모두 지우기 (되돌릴 수 없으니 주의)
uv run python manage.py flush

# 이미 있는 DB 테이블을 읽어 models.py 코드를 만들어 출력
uv run python manage.py inspectdb
```

### 마이그레이션 되돌리기와 정리

```bash
# blog 앱을 0001 번 마이그레이션 상태로 되돌리기
uv run python manage.py migrate blog 0001

# blog 앱의 마이그레이션을 모두 되돌리기 (테이블이 삭제된다)
uv run python manage.py migrate blog zero

# 0001 부터 0004 까지 쌓인 마이그레이션 파일을 하나로 합치기
uv run python manage.py squashmigrations blog 0004

# 마이그레이션 파일 하나를 더 짧게 정리하기
uv run python manage.py optimizemigration blog 0002
```

### 배포와 정적 파일

```bash
# CSS, JS 같은 정적 파일을 STATIC_ROOT 폴더 한곳으로 모으기 (배포할 때 사용)
uv run python manage.py collectstatic

# 정적 파일이 실제로 어느 폴더에 있는지 찾기
uv run python manage.py findstatic css/style.css

# 배포에 필요한 보안 설정(DEBUG, SECRET_KEY 등)까지 검사
uv run python manage.py check --deploy
```

### 설정 확인과 기타

```bash
# Django 기본값과 다른 설정만 보기
uv run python manage.py diffsettings

# 만료된 로그인 세션을 DB 에서 지우기
uv run python manage.py clearsessions

# DB 를 캐시 저장소로 쓸 때 캐시 테이블 만들기
uv run python manage.py createcachetable

# 이메일 설정이 맞는지 테스트 메일 보내기
uv run python manage.py sendtestemail you@example.com

# 다국어 번역 파일(.po) 만들기, 컴파일하기(.mo)
uv run python manage.py makemessages -l ko
uv run python manage.py compilemessages

# fixture 데이터를 넣은 임시 DB 로 서버 띄우기 (실제 DB 는 건드리지 않음)
uv run python manage.py testserver blog.json
```

### 패키지가 추가하는 명령

패키지를 설치하고 `INSTALLED_APPS`에 등록하면 명령이 늘어난다.
예를 들어 djangorestframework 의 `rest_framework.authtoken`을 등록하면 `drf_create_token` 명령이 생긴다.
지금 쓸 수 있는 전체 목록은 `uv run python manage.py help`로 확인한다.

## 장별로 쓰는 명령

| 장 | 주로 쓰는 명령 |
|---|---|
| 1장, 2장 | `startproject`, `startapp`, `runserver` |
| 3장 | 위 명령 + `makemigrations`, `migrate`, `createsuperuser`, `shell` |
| 4장 | 3장과 같음 |
