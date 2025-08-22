from django.contrib import admin

# Register your models here.
from .models import ContactMessage , SiteConfig

admin.site.register(ContactMessage)
admin.site.register(SiteConfig)
