from django.shortcuts import render
from django.core.mail import send_mail, send_mass_mail, mail_admins, get_connection
from django.core.mail import EmailMultiAlternatives, EmailMessage, BadHeaderError
from django.template.loader import render_to_string
from rest_framework.decorators import api_view
from rest_framework import serializers, status
from rest_framework.response import Response
import os
from django.conf import settings, global_settings

# Create your views here.

@api_view(['POST', 'GET'])
def send_raw_message(request):
    try:
        send_mail(
            subject="Subject here",
            message="Here is the message.",
            from_email="from@example.com",
            recipient_list=[("Toto", "to@example.com")],
            fail_silently=False,
        )
    except BadHeaderError as e:
        return Response(data={
            "success": False,
            "message": "Invalid Header found."
        }, status=status.HTTP_400_BAD_REQUEST)
    
    return Response(data={
        "success": True,
        "message": "Message envoyé"
    }, status=status.HTTP_200_OK)

@api_view(['POST', 'GET'])
def send_raw_mass_message(request):
    send_mass_mail(
        (
            (
                "Subject here",
                "Here is the message.",
                "from@example.com",
                ["first@example.com", "other@example.com"],
            ),
            (
                "Subject here",
                "Here is the message.",
                "from@example.com",
                ["first2@example.com", "other2@example.com"],
            )
        ),
        fail_silently=False,
    )

    return Response(data={
        "success": True,
        "message": "Message envoyé"
    }, status=status.HTTP_200_OK)

@api_view(['POST', 'GET'])
def send_mail_to_admins(request):
    mail_admins(
        "Un mail pour les ADMINS",
        "Ceci est un test",
        fail_silently=False,
        connection=None,
        html_message=render_to_string("emails/test2.html", context={})
    )
    
    return Response(data={
        "success": True,
        "message": "Message envoyé"
    }, status=status.HTTP_200_OK)

@api_view(['POST', 'GET'])
def send_complexe_message(request):
    text_content = render_to_string(
        "emails/test.txt", 
        context={
            "username": 42
        },
    )
    html_content = render_to_string(
        "emails/test.html", 
        context={
            "username": 42
        },
    )

    msg = EmailMultiAlternatives( 
        subject="Complexe Message",
        body=text_content,
        from_email="from@example.com",
        to=["to@example.com"],
        headers={"List-Unsubscribe": "<mailto:unsub@example.com>"},
    )
    msg.attach_alternative(html_content, "text/html") 
    msg.send()

    return Response(data={
        "success": True,
        "message": "Message envoyé"
    }, status=status.HTTP_200_OK)

@api_view(['POST', 'GET'])
def send_advanced_email(request):
    message = EmailMessage(
        subject="Hello Guys!",
        body="Un texte",
        from_email="Fred <fed@gmail.com>",
        to=["Jean <jean@gmail.com>"],
        bcc=["gerard@gmail.com"],
        # cc=[""],
        # reply_to=[""],
        # headers={"Message-ID": "foo"},
    )

    message.send(fail_silently=True)

    return Response(data={
        "success": True,
        "message": "Message envoyé"
    }, status=status.HTTP_200_OK)

@api_view(['POST', 'GET'])
def send_advanced_email_with_attach(request):
    # Chemin absolu vers le fichier
    chemin_fichier = os.path.join(settings.BASE_DIR, "media", "storage", "attachment", "appstore.png")

    # Vérification que le fichier existe bien
    if not os.path.exists(chemin_fichier):
        print(f"Erreur : le fichier {chemin_fichier} n'existe pas.")
        return
    
    # Lecture du contenu du fichier en mode binaire
    with open(chemin_fichier, "rb") as f:
        contenu_fichier = f.read()

    message = EmailMessage(
        subject="Hello Guys!",
        body="Un texte",
        from_email="Fred <fed@gmail.com>",
        to=["Jean <jean@gmail.com>"],
        bcc=["gerard@gmail.com"],
        # cc=[""],
        # reply_to=[""],
        # headers={"Message-ID": "foo"},
        # attachments=[("profile-pic.png", contenu_fichier, "image/png")]
    )

    message.attach("appstore.png", contenu_fichier, "image/png")

    message.send(fail_silently=True)

    return Response(data={
        "success": True,
        "message": "Message envoyé"
    }, status=status.HTTP_200_OK)

@api_view(['POST', 'GET'])
def send_advanced_email_with_attach_file(request):
    message = EmailMessage(
        subject="Hello Guys!",
        body="Un texte",
        from_email="Fred <fed@gmail.com>",
        to=["Jean <jean@gmail.com>"],
        bcc=["gerard@gmail.com"],
        # cc=[""],
        # reply_to=[""],
        # headers={"Message-ID": "foo"},
    )
    message.attach_file("media/storage/attachment/profile-pic.png")

    message.send(fail_silently=True)

    return Response(data={
        "success": True,
        "message": "Message envoyé"
    }, status=status.HTTP_200_OK)