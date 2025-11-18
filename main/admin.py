from django.contrib import admin
admin.site.enable_nav_sidebar = False
# Register your models here.
from .models import Contact
admin.site.register(Contact)