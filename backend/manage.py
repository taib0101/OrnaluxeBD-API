"""
    Author: Mustain Mustain Taib
    Designation: Software Engineer
"""

from django.core.management import execute_from_command_line
from django.conf import settings
import uvicorn
import sys
import os

def run_uvicorn():
    uvicorn.run(
        "backend.asgi:application", 
        host=settings.HOST, 
        port=settings.BIND_PORT, 
        reload=True, 
        log_level="info"
    )

def main():

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "backend.settings")

    if "runuvicorn" in sys.argv:
        run_uvicorn() # python3 backend/manage.py runuvicorn
    else:
        execute_from_command_line(sys.argv) # python3 backend/manage.py runuvicorn 0.0.0.0:8000


if __name__ == '__main__':
    main()