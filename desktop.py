import os
import threading
import time
import webview
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
import django
django.setup()
from django.core.management import call_command

def start_django():
    call_command('runserver', '127.0.0.1:8000', '--noreload')

threading.Thread(target=start_django, daemon=True).start()
time.sleep(2)
webview.create_window(
    'Game Library',
    'http://127.0.0.1:8000',
    width=1200,
    height=800
)
webview.start()