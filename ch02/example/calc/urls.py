"""calc 앱의 URL 설정 파일.

왜 필요한가:
    어떤 URL 로 요청이 오면 어떤 View 함수를 실행할지 연결한다.
    startapp 이 만들어 주지 않으므로 직접 만들어야 하며,
    config/urls.py 에서 include('calc.urls') 로 연결해야 동작한다.
"""
from django.urls import path

from . import views

# config/urls.py 에서 'api/' 아래로 연결했으므로 실제 주소는 /api/add/ 처럼 된다
urlpatterns = [
    path('add/', views.add),        # 덧셈   /api/add/?a=1&b=2
    path('sub/', views.subtract),   # 뺄셈   /api/sub/?a=1&b=2
    path('mul/', views.multiply),   # 곱셈   /api/mul/?a=1&b=2
    path('div/', views.divide),     # 나눗셈 /api/div/?a=1&b=2
]
