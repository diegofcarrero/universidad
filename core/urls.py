from django.contrib import admin
from django.urls import path, include
from universidad import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),  # la página principal
    path("", include("universidad.urls")),  # rutas de la app universidad
]
