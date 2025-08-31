from django.urls import path
from . import views


urlpatterns = [
    path("programas/", views.lista_programas, name="lista_programas"),
    path("programa/<int:pk>/", views.detalle_programa, name="detalle_programa"),
    path("cursos/", views.lista_cursos, name="lista_cursos"),
    path("curso/<int:pk>/", views.detalle_curso, name="detalle_curso"),
    path("estudiantes/", views.lista_estudiantes, name="lista_estudiantes"),
    path("estudiante/<int:pk>/", views.detalle_estudiante, name="detalle_estudiante"),
    path("matricula/registrar/", views.registrar_matricula, name="registrar_matricula"),
]