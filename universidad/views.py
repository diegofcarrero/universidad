from django.shortcuts import render, get_object_or_404
from .models import Estudiante, Programa, Curso, Matricula

def home(request):
    return render(request, "universidad/home.html")

def lista_programas(request):
    return render(request, "universidad/lista_programas.html")

def detalle_programa(request, id):
    return render(request, "universidad/detalle_programa.html", {"id": id})

def lista_cursos(request):
    return render(request, "universidad/lista_cursos.html")

def detalle_curso(request, id):
    return render(request, "universidad/detalle_curso.html", {"id": id})

def lista_estudiantes(request):
    estudiantes = Estudiante.objects.all()
    return render(request, "universidad/lista_estudiantes.html")

def detalle_estudiante(request, id):
    estudiante = get_objet_or_404(Estudiante, pk=pk)
    return render(request, "universidad/detalle_estudiante.html", {"id": id})

def registrar_matricula(request):
    return render(request, "universidad/registrar_matricula.html")
