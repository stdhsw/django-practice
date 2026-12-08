# Django 실습 프로젝트

Django를 장(chapter)별로 연습하는 저장소다.
각 장마다 Claude가 참고용 `example` 프로젝트를 만들고, 사용자가 그것을 보며 `practice` 프로젝트를 직접 만든다.

## 디렉토리 구조

```
1_django_practice/
├── CLAUDE.md
├── .vscode/
│   └── launch.json   # 장별 example/practice 디버그 설정 (F5 실행)
├── docs/       # 학습 정리 문서
│   ├── DJANGO_STRUCTURE.md   # Django 프로젝트 구조와 요청 흐름 정리
│   ├── DJANGO_COMMANDS.md    # 자주 쓰는 Django 명령어 정리
│   └── VSCODE_DEBUGGING.md   # VS Code 브레이크포인트 디버깅 방법
├── ch01/
│   ├── README.md   # 환경 구성 방법
│   ├── example/    # Claude가 작성하는 참고 프로젝트
│   └── practice/   # 사용자가 직접 작성하는 실습 프로젝트
├── ch02/
│   ├── example/
│   └── practice/
├── ch03/
│   ├── example/
│   └── practice/
└── ch04/
    ├── example/
    └── practice/
```

## 장별 실습 주제

### 1장: Hello World
- 화면에 `Hello, World!`만 출력하는 가장 단순한 프로젝트
- 다룰 내용: 프로젝트와 앱 생성, URL 연결, View 함수 하나
- DB는 사용하지 않는다.

### 2장: 사칙연산 API
- 덧셈, 뺄셈, 곱셈, 나눗셈을 수행하는 API 만들기
- 다룰 내용: 쿼리 파라미터 읽기, JSON 응답, 잘못된 입력과 0으로 나누기 처리
- DB는 사용하지 않는다.

### 3장: Django + PostgreSQL 블로그
- PostgreSQL을 연결해 블로그 만들기
- 다룰 내용: DB 설정, Model, 마이그레이션, 게시글 CRUD

### 4장: Django + PostgreSQL + JWT 로그인
- JWT로 로그인 처리하기
- 다룰 내용: 회원가입, 로그인, 토큰 발급과 갱신, 인증이 필요한 API

## 개발 환경

- 파이썬 환경과 패키지는 `uv`로 관리한다. (`uv init --bare`, `uv add`, `uv run`)
- `example/`과 `practice/`는 각각 독립된 uv 프로젝트다.
- PostgreSQL은 Docker 컨테이너로 실행한다. (3장 포트 5432, 4장 포트 5433)
- 각 장의 `README.md`에 환경 구성 명령을 정리해 두었다. `practice`는 이 문서를 따라 구성한다.

## 작업 규칙

- Claude는 각 장의 `example/`만 작성한다. `practice/`는 사용자의 실습 공간이므로 요청이 없으면 수정하지 않는다.
- `example` 코드는 학습용이므로 주석을 한국어로 충분히 달고, 단계별로 이해하기 쉽게 작성한다.
- `example`의 모든 파이썬 파일 맨 위에는 "이 파일이 왜 필요한지"를 설명하는 한글 docstring을 단다. Django가 자동으로 만든 파일(`manage.py`, `settings.py`, `apps.py`, 빈 `__init__.py` 등)도 포함하며, 영어로 된 기본 docstring은 한글 설명으로 바꾼다. 형식은 아래와 같다.

  ```python
  """<파일 역할 한 줄 요약>.

  왜 필요한가:
      <Django가 이 파일을 언제, 어떻게 사용하는지>
      <이번 장에서 비어 있다면 그 이유와 어느 장에서 쓰는지>
  """
  ```
- 각 장 디렉토리(`chNN/`)에는 환경 구성 방법을 적은 `README.md`를 둔다. 명령어마다 짧은 한국어 주석을 단다.
- 각 장의 `README.md`에는 "작업할 파일" 섹션을 두고, `practice`에서 새로 만들거나 고쳐야 하는 파일을 작업 순서대로 적는다. 파일마다 생성/수정 구분, 할 일, 그 순서인 이유를 짧게 쓴다. 자동 생성된 그대로 두는 파일은 따로 한 줄로 알린다. 이 섹션은 그 장의 `example`을 만들 때 함께 작성한다.
- 새 장의 `example`을 만들면 `.vscode/launch.json`에 그 장의 `practice`(포트 8000)와 `example`(포트 8001) 디버그 설정을 추가한다. 포트가 기본값(8000)이어도 `args`에 포트 번호를 명시한다.
- 개념 설명이나 학습 정리 문서는 `docs/`에 마크다운으로 만들고, 새 문서를 추가하면 위 디렉토리 구조에도 적는다.
- 사용자가 `practice` 코드의 리뷰를 요청하면 `example`과 비교해 차이점과 개선점을 설명한다.
