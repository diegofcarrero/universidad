from django.shortcuts import render, get_object_or_404
from .models import Estudiante, Programa, Curso, Matricula


def home(request):
    return render(request, "universidad/home.html")

def lista_programas(request):
    programas = Programa.objects.all()
    return render(request, "universidad/lista_programas.html", {"programas": programas})


def detalle_programa(request, id):
    programa = get_object_or_404(Programa, pk=id)
    return render(request, "universidad/detalle_programa.html", {"programa": programa})

def lista_cursos(request):
    cursos = Curso.objects.all()
    return render(request, "universidad/lista_cursos.html", {"cursos": cursos})


def detalle_curso(request, id):
    curso = get_object_or_404(Curso, pk=id)
    return render(request, "universidad/detalle_curso.html", {"curso": curso})

def lista_estudiantes(request):
    estudiantes = Estudiante.objects.all()
    return render(request, "universidad/lista_estudiantes.html", {"estudiantes": estudiantes})


def detalle_estudiante(request, id):
    estudiante = get_object_or_404(Estudiante, pk=id)
    return render(request, "universidad/detalle_estudiante.html", {"estudiante": estudiante})

def registrar_matricula(request):
    return render(request, "universidad/registrar_matricula.html")
