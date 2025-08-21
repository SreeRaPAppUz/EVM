from django.contrib import admin
from EVM .models import ContactUs
from users.models import Event

admin.site.register(ContactUs)
admin.site.register(Event)
