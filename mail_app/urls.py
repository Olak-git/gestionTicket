from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)
from django.urls import path, include
from .views import (
    send_raw_message, 
    send_raw_mass_message, 
    send_complexe_message, 
    send_mail_to_admins,
    send_advanced_email,
    send_advanced_email_with_attach
)

urlpatterns = [
    path("raw/", send_raw_message, name="send-raw-message"),
    path("raw/mass", send_raw_mass_message, name="send-raw-mass-message"),
    path("raw/admins/", send_mail_to_admins, name="send-admins-message"),
    path("complexe/", send_complexe_message, name="send-complexe-message"),
    path("advanced/", send_advanced_email, name="send-advanced-message"),
    path("advanced/attachs/", send_advanced_email_with_attach, name="send-advanced-with-attachs-message"),
    
    path("schema/", SpectacularAPIView.as_view(), name="schema"),
]
