from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from django.conf import settings
from django.contrib.auth import get_user_model
from ticket_app.models import Ticket
from django.core.mail import send_mail

# Récupère le modèle utilisateur configuré pour votre projet
User = get_user_model()

@receiver(post_save, sender=Ticket)
def notify(sender, instance, created, **kwargs):
    """
    Récepteur qui affiche un text après la création d'un ticket.
    """
    if created:
        print(sender)
        print(instance.title)
        print("Ticket créé")
