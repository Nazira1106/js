from django.contrib import admin
from .models import Category, Avtor, NewsSite

# Modellarni admin panelda ko'rinadigan qilamiz
admin.site.register(Category)
admin.site.register(Avtor)
admin.site.register(NewsSite)
# Register your models here.
