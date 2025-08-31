from django.shortcuts import render, get_object_or_404, redirect
from .models import Programa, Curso, Estudiante, Matricula
from .forms import MatriculaForm


def lista_programas(request):
    programas = Programa.objects.all()
    return render(request, "academia/lista_programas.html", {"programas": programas})

def detalle_programa(request, pk):
    programa = get_object_or_404(Programa, pk=pk)
    return render(request, "academia/detalle_programa.html", {"programa": programa})

def lista_cursos(request):
    cursos = Curso.objects.all()
    return render(request, "academia/lista_cursos.html", {"cursos": cursos})

def detalle_curso(request, pk):
    curso = get_object_or_404(Curso, pk=pk)
    return render(request, "academia/detalle_curso.html", {"curso": curso})

def lista_estudiantes(request):
    estudiantes = Estudiante.objects.all()
    return render(request, "academia/lista_estudiantes.html", {"estudiantes": estudiantes})

def detalle_estudiante(request, pk):
    estudiante = get_object_or_404(Estudiante, pk=pk)
    return render(request, "academia/detalle_estudiante.html", {"estudiante": estudiante})

def registrar_matricula(request):
    if request.method == "POST":
        form = MatriculaForm(request.POST)
    if form.is_valid():
        form.save()
        return redirect("lista_estudiantes")
    else:
        form = MatriculaForm()
        return render(request, "academia/registrar_matricula.html", {"form": form})