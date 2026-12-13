from django.contrib import admin

from .models import Recado


@admin.register(Recado)
class RecadoAdmin(admin.ModelAdmin):
    list_display = ("autor", "texto", "avatar", "likes", "creado")
    list_filter = ("avatar", "creado")
    search_fields = ("autor", "texto")
    ordering = ("-creado",)
