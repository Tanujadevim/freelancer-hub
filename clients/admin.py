from django.contrib import admin
from .models import Client, Project, Payment

admin.site.register(Client)
admin.site.register(Project)
admin.site.register(Payment)