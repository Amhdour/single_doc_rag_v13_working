from celery import Celery
import os

CELERY_BROKER = os.getenv('CELERY_BROKER_URL', os.getenv('REDIS_URL','redis://localhost:6379/0'))
app = Celery('tasks', broker=CELERY_BROKER, backend=CELERY_BROKER)
