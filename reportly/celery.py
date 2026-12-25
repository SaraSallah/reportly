import os
from celery import Celery



os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'reportly.settings')

app = Celery('reportly') #create celery app instance
#Loads Celery settings from Django settings, using the CELERY_ prefix.
app.config_from_object('django.conf:settings', namespace='CELERY') 

app.autodiscover_tasks() #Searches installed Django apps for tasks.py modules.