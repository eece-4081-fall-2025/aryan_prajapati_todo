from django.contrib import admin
from .models import Task  # import your model

admin.site.register(Task)  # register it so it shows in admin panel
