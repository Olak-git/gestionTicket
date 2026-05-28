from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings

@shared_task
def send_welcome_email_task(user_email):
    """Tâche pour envoyer un e-mail de bienvenue."""
    send_mail(
        'Bienvenue sur notre site',
        'Bonjour, merci de vous être inscrit.',
        settings.DEFAULT_FROM_EMAIL,
        [user_email],
        fail_silently=False,
    )