# VS Code 디버깅

브레이크포인트를 걸고 Django 서버를 디버그 모드로 실행하는 방법.

## 준비

- VS Code 확장: **Python**(`ms-python.python`), **Python Debugger**(`ms-python.debugpy`)
- 해당 장의 `practice`에서 `uv add django`까지 마쳐서 `.venv`가 있어야 한다.
- VS Code는 저장소 최상위(`1_django_practice/`)를 연다.

## 디버그 설정

설정은 [.vscode/launch.json](../.vscode/launch.json)에 장별로 들어 있다.

| 설정 이름 | 실행 위치 | 포트 |
|---|---|---|
| `chNN practice` | `chNN/practice` | 8000 |
| `chNN example` | `chNN/example` | 8001 |

포트가 달라서 practice와 example을 동시에 띄울 수 있다.

설정 하나는 아래처럼 생겼다.

```jsonc
{
  "name": "ch01 practice",
  "type": "debugpy",
  "request": "launch",
  "python": "${workspaceFolder}/ch01/practice/.venv/bin/python",  // 사용할 가상환경
  "program": "${workspaceFolder}/ch01/practice/manage.py",
  "args": ["runserver", "8000"],                                  // manage.py runserver 8000
  "cwd": "${workspaceFolder}/ch01/practice",                      // 실행 위치
  "django": true,                                                 // Django 디버깅 기능
  "justMyCode": true                                              // 내 코드에서만 멈춤
}
```

## 실행 순서

1. 멈추고 싶은 줄의 줄 번호 왼쪽을 클릭해 브레이크포인트(빨간 점)를 건다.
   - 예: `hello/views.py`의 `return HttpResponse('Hello, World!')`
2. 실행 및 디버그 패널(`Cmd+Shift+D`)에서 설정(예: `ch01 practice`)을 고른다.
3. `F5`로 실행한다.
4. 브라우저에서 http://127.0.0.1:8000 에 접속하면 브레이크포인트에서 멈춘다.

## 멈췄을 때

| 키 | 동작 |
|---|---|
| `F10` | 다음 줄로 (함수 안으로 들어가지 않음) |
| `F11` | 함수 안으로 들어가기 |
| `Shift+F11` | 현재 함수에서 나오기 |
| `F5` | 다음 브레이크포인트까지 계속 실행 |
| `Shift+F5` | 디버깅 종료 |

- **변수 패널**: `request`를 펼치면 `method`, `path`, `GET` 같은 요청 정보를 볼 수 있다.
- **디버그 콘솔**: `request.path`처럼 입력하면 그 시점의 값을 바로 확인할 수 있다.

## 자주 겪는 문제

| 증상 | 원인과 해결 |
|---|---|
| `That port is already in use.` | 터미널에서 띄운 `runserver`가 같은 포트를 쓰고 있다. 하나만 실행한다. |
| 파이썬을 찾을 수 없다는 에러 | `.venv`가 없다. 해당 폴더에서 `uv sync`(또는 `uv add django`)를 실행한다. |
| 브레이크포인트에서 멈추지 않음 | 다른 장이나 example 설정을 골랐는지, 접속한 포트가 맞는지 확인한다. |
