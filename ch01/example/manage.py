#!/usr/bin/env python
"""Django 관리 명령을 실행하는 진입점 파일.

왜 필요한가:
    runserver(개발 서버 실행), startapp(앱 생성), migrate(DB 반영) 같은
    Django 명령은 모두 'uv run python manage.py <명령>' 으로 실행한다.
    이 파일이 어떤 설정(config.settings)을 쓸지 정해 주고 명령을 Django에 넘긴다.
    직접 수정할 일은 거의 없다.
"""
import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
