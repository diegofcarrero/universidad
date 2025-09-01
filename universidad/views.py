from django.shortcuts import render

def home(request):
    return render(request, "home.html")

def lista_programas(request):
    return render(request, "programas/lista_programas.html")

def detalle_programa(request, id):
    return render(request, "programas/detalle_programa.html", {"id": id})

def lista_cursos(request):
    return render(request, "cursos/lista_cursos.html")

def detalle_curso(request, id):
    return render(request, "cursos/detalle_curso.html", {"id": id})

def lista_estudiantes(request):
    return render(request, "estudiantes/lista_estudiantes.html")

def detalle_estudiante(request, id):
    return render(request, "estudiantes/detalle_estudiante.html", {"id": id})

def registrar_matricula(request):
    return render(request, "matriculas/registrar.html")
