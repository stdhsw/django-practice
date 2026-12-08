"""프로젝트의 최상위 URL 설정 파일.

왜 필요한가:
    요청이 들어오면 Django는 settings.py 의 ROOT_URLCONF 가 가리키는
    이 파일의 urlpatterns 부터 확인해서 어떤 View 로 보낼지 정한다.
    앱별 URL 은 include() 로 각 앱의 urls.py 에 넘겨서 관리한다.

참고: https://docs.djangoproject.com/en/6.1/topics/http/urls/
"""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    # 'api/' 로 시작하는 요청은 calc 앱의 urls.py 로 넘긴다
    # 예: /api/add/ → calc/urls.py 의 'add/' 와 이어 붙어서 처리된다
    path('api/', include('calc.urls')),
]
