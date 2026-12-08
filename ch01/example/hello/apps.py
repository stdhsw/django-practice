"""앱 자체의 설정 파일.

왜 필요한가:
    Django가 이 앱을 불러올 때 앱의 이름(name) 같은 정보를 여기서 읽는다.
    settings.py 의 INSTALLED_APPS 에 'hello' 를 적으면 이 HelloConfig 가 사용된다.
    보통은 startapp 이 만든 그대로 둔다.
"""
from django.apps import AppConfig


class HelloConfig(AppConfig):
    name = 'hello'
