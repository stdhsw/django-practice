"""hello 패키지 표시 파일.

왜 필요한가:
    파이썬은 __init__.py 가 있는 폴더를 패키지로 인식한다.
    이 파일이 있어야 settings.py 의 INSTALLED_APPS 에 'hello' 를 등록하고
    'hello.urls', 'hello.views' 처럼 import 할 수 있다.
    내용은 비어 있어도 된다.
"""
