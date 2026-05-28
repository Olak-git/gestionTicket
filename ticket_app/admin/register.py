from django.contrib import admin
from ticket_app.models import Ticket, Comment, Attachment
from .custom.forms import CustomUserAdmin
from django.contrib.auth import get_user_model
User = get_user_model()

# admin.site.register(User)

# Pour les utilisateurs existants, ré-enregistrer le modèle avec la classe Admin personnalisée
# admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)

class CustomTicketAdmin(admin.ModelAdmin):
    list_display = ('title', 'priority', 'status', 'author')

admin.site.register(Ticket, CustomTicketAdmin)
# admin.site.register(Comment)
# admin.site.register(Attachment)
