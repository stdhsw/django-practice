# Django 프로젝트 구조

## 프로젝트와 앱

Django는 **프로젝트** 하나 안에 **앱** 여러 개를 두는 구조다.

| | 프로젝트 | 앱 |
|---|---|---|
| 뜻 | 웹사이트 전체 | 기능 하나 (블로그, 회원 등) |
| 만드는 명령 | `django-admin startproject config .` | `python manage.py startapp hello` |
| 개수 | 1개 | 여러 개 |
| 하는 일 | 전체 설정, 앱 연결 | 실제 기능 구현 |

## 전체 구조 (1장 기준)

```
example/
├── manage.py            # Django 명령 실행 (runserver, startapp, migrate 등)
├── config/              # 프로젝트 폴더: 전체 설정
│   ├── __init__.py      # 파이썬 패키지 표시
│   ├── settings.py      # 전체 설정 (앱 등록, DB, 디버그 모드 등)
│   ├── urls.py          # 최상위 URL: 요청을 어느 앱으로 보낼지 결정
│   ├── asgi.py          # 배포용 서버 진입점 (비동기)
│   └── wsgi.py          # 배포용 서버 진입점 (동기)
└── hello/               # 앱 폴더: 실제 기능
    ├── __init__.py      # 파이썬 패키지 표시
    ├── apps.py          # 앱 설정 (이름 등)
    ├── views.py         # 요청을 받아 응답을 만드는 함수
    ├── urls.py          # 앱 URL: 어느 View를 실행할지 결정 (직접 만듦)
    ├── models.py        # DB 테이블 정의 (3장부터 사용)
    ├── admin.py         # 관리자 페이지 등록 (3장부터 사용)
    ├── tests.py         # 테스트 코드
    └── migrations/      # DB 변경 기록 (3장부터 사용)
        └── __init__.py
```

## 자주 다루는 파일

1장에서 직접 손대는 파일은 아래 4개다. 나머지는 자동 생성된 그대로 둔다.

| 파일 | 하는 일 | 1장에서 할 일 |
|---|---|---|
| `config/settings.py` | 프로젝트 전체 설정 | `INSTALLED_APPS`에 `'hello'` 추가 |
| `config/urls.py` | 요청을 앱으로 분배 | `include('hello.urls')` 추가 |
| `hello/urls.py` | 앱 안에서 View 연결 | 새로 만들어 `path('', views.hello_world)` 작성 |
| `hello/views.py` | 응답 만들기 | `hello_world` 함수 작성 |

## 요청이 처리되는 흐름

브라우저에서 `http://127.0.0.1:8000/`에 접속하면 아래 순서로 처리된다.

```
브라우저 요청 (GET /)
   │
   ▼
config/settings.py   ROOT_URLCONF = 'config.urls' 로 시작 파일을 찾음
   │
   ▼
config/urls.py       path('', include('hello.urls'))  → hello 앱으로 넘김
   │
   ▼
hello/urls.py        path('', views.hello_world)      → View 함수 선택
   │
   ▼
hello/views.py       hello_world() 가 HttpResponse('Hello, World!') 반환
   │
   ▼
브라우저에 Hello, World! 출력
```

## 앞으로 장마다 추가되는 것

| 장 | 새로 쓰는 파일 |
|---|---|
| 2장 사칙연산 API | `views.py`에 함수 여러 개, JSON 응답 |
| 3장 블로그 | `models.py`, `migrations/`, `admin.py`, `settings.py`의 `DATABASES` |
| 4장 JWT 로그인 | 회원 앱(`accounts`) 추가, `settings.py`의 인증 설정 |
