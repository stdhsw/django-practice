"""ASGI 서버용 진입점 파일.

왜 필요한가:
    배포할 때 Uvicorn, Daphne 같은 ASGI 서버가 이 파일의 application 을 불러
    Django를 실행한다. 비동기(async) 처리를 지원하는 방식이다.
    개발 중 runserver 를 쓸 때는 직접 수정할 일이 없다.

참고: https://docs.djangoproject.com/en/6.1/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

application = get_asgi_application()
