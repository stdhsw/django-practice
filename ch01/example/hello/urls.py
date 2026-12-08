"""hello 앱의 URL 설정 파일.

왜 필요한가:
    어떤 URL 로 요청이 오면 어떤 View 함수를 실행할지 연결한다.
    startapp 이 만들어 주지 않으므로 직접 만들어야 하며,
    config/urls.py 에서 include('hello.urls') 로 연결해야 동작한다.
"""
from django.urls import path

from . import views

urlpatterns = [
    # http://127.0.0.1:8000/ 로 접속하면 hello_world 함수가 실행된다
    path('', views.hello_world),
]
