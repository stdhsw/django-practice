"""요청을 받아 응답을 만드는 View 함수 모음.

왜 필요한가:
    URL 에 맞는 요청이 들어오면 Django는 urls.py 에 연결된 View 함수를 실행한다.
    View 함수는 request(요청 정보)를 받아서 응답을 돌려준다.
    실제로 "무엇을 응답할지"를 작성하는 곳이다.
"""
from django.http import HttpResponse


def hello_world(request):
    # HttpResponse 는 문자열을 그대로 응답한다
    return HttpResponse('Hello, World!')
