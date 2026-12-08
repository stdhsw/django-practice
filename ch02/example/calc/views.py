"""요청을 받아 응답을 만드는 View 함수 모음.

왜 필요한가:
    URL 에 맞는 요청이 들어오면 Django는 urls.py 에 연결된 View 함수를 실행한다.
    View 함수는 request(요청 정보)를 받아서 응답을 돌려준다.
    2장에서는 쿼리 파라미터로 받은 두 숫자를 계산해 JSON 으로 응답한다.
"""
from django.http import JsonResponse


def get_numbers(request):
    """쿼리 파라미터 a, b 를 읽어 숫자(float)로 바꿔 돌려준다.

    네 API 가 모두 같은 방식으로 숫자를 읽으므로 함수 하나로 묶었다.
    - a 나 b 가 없으면 KeyError 가 난다.
    - 숫자가 아닌 값(예: 'abc')이면 ValueError 가 난다.
    """
    # request.GET 은 쿼리 파라미터(?a=1&b=2)를 담고 있다. 값은 항상 문자열이다.
    a = float(request.GET['a'])
    b = float(request.GET['b'])
    return a, b


def bad_request(message):
    """잘못된 요청일 때 400 상태 코드와 에러 메시지를 JSON 으로 돌려준다."""
    return JsonResponse({'error': message}, status=400)


# 덧셈: GET /api/add/?a=1&b=2  →  {"a": 1.0, "b": 2.0, "result": 3.0}
def add(request):
    try:
        a, b = get_numbers(request)
    except (KeyError, ValueError):
        return bad_request('a and b must be numbers')
    return JsonResponse({'a': a, 'b': b, 'result': a + b})


# 뺄셈: GET /api/sub/?a=5&b=2  →  {"a": 5.0, "b": 2.0, "result": 3.0}
def subtract(request):
    try:
        a, b = get_numbers(request)
    except (KeyError, ValueError):
        return bad_request('a and b must be numbers')
    return JsonResponse({'a': a, 'b': b, 'result': a - b})


# 곱셈: GET /api/mul/?a=3&b=4  →  {"a": 3.0, "b": 4.0, "result": 12.0}
def multiply(request):
    try:
        a, b = get_numbers(request)
    except (KeyError, ValueError):
        return bad_request('a and b must be numbers')
    return JsonResponse({'a': a, 'b': b, 'result': a * b})


# 나눗셈: GET /api/div/?a=8&b=2  →  {"a": 8.0, "b": 2.0, "result": 4.0}
def divide(request):
    try:
        a, b = get_numbers(request)
    except (KeyError, ValueError):
        return bad_request('a and b must be numbers')

    # 0 으로 나누면 파이썬에서 ZeroDivisionError 가 나서 500 에러가 된다.
    # 그 전에 직접 확인해서 400 으로 알려 준다.
    if b == 0:
        return bad_request('cannot divide by zero')

    return JsonResponse({'a': a, 'b': b, 'result': a / b})
