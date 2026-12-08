"""WSGI 서버용 진입점 파일.

왜 필요한가:
    배포할 때 Gunicorn 같은 WSGI 서버가 이 파일의 application 을 불러
    Django를 실행한다. 전통적인 동기 방식이다.
    개발 중 runserver 도 내부적으로 이 application 을 사용하지만, 직접 수정할 일은 없다.

참고: https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

application = get_wsgi_application()
