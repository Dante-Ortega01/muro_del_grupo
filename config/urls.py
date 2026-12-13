from django.contrib import admin
from django.urls import path

from recados import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("admin/", admin.site.urls),
    path("api/recados/", views.lista, name="lista-recados"),
    path("api/recados/<int:recado_id>/", views.detalle, name="detalle-recado"),
    path("api/recados/<int:recado_id>/like/", views.like, name="like-recado"),
]
