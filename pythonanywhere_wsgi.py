import os
import sys

path = '/home/Wisamingo/wisamingo'
if path not in sys.path:
    sys.path.insert(0, path)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'wisamigo_project.settings')

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
