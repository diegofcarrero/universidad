from django.contrib import admin
from .models import Programa, Curso, Estudiante, Matricula


@admin.register(Programa)
class ProgramaAdmin(admin.ModelAdmin):
    list_display = ("codigo", "nombre")
    search_fields = ("nombre", "codigo")


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ("codigo", "nombre", "programa")
    list_filter = ("programa",)


@admin.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ("apellidos", "nombres", "correo", "programa")
    search_fields = ("apellidos", "nombres", "correo")


@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display = ("estudiante", "curso", "estado", "fecha", "nota")
    list_filter = ("estado", "curso", "estudiante")