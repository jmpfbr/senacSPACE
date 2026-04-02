from django.contrib import admin
from galeria.models import Fotografia

class ListandoFotografias(admin.ModelAdmin):
    list_display = ("id", "nome", "foto")
    list_display_links = ("nome",)
    list_filter = ("nome",)

# Register your models here.
admin.site.register(Fotografia, ListandoFotografias)

