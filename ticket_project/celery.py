import os
from celery import Celery

# Configure l'application Celery pour Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ticket_project.settings')

app = Celery('ticket_project')
app.config_from_object('django.conf:settings', namespace='CELERY')

# Découvre et charge automatiquement les tâches
app.autodiscover_tasks()

@app.task(bind=True)
def debug_task(self):
    print(f'Request: {self.request!r}')