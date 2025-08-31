from django.db import models

class Programa(models.Model):
    nombre = models.CharField(max_length=120, unique=True)
    codigo = models.CharField(max_length=10, unique=True)
    descripcion = models.TextField(blank=True)

    class Meta:
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.codigo} — {self.nombre}"

class Curso(models.Model):
    programa = models.ForeignKey(Programa, on_delete=models.CASCADE, related_name='cursos')
    nombre = models.CharField(max_length=120)
    codigo = models.CharField(max_length=10, unique=True)
    creditos = models.PositiveSmallIntegerField(default=3)

    class Meta:
        ordering = ["codigo"]
        unique_together = ("programa", "nombre")

    def __str__(self):
        return f"{self.codigo} — {self.nombre}"

class Estudiante(models.Model):
    nombres = models.CharField(max_length=60)
    apellidos = models.CharField(max_length=60)
    correo = models.EmailField(unique=True)
    programa = models.ForeignKey(Programa, on_delete=models.SET_NULL, null=True, blank=True, related_name='estudiantes')
    fecha_ingreso = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ["apellidos", "nombres"]

    def __str__(self):
        return f"{self.apellidos}, {self.nombres}"

class Matricula(models.Model):
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE, related_name='matriculas')
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, related_name='matriculas')
    fecha = models.DateField(auto_now_add=True)
    estado = models.CharField(max_length=20, default='activo', choices=[
        ('activo', 'Activo'),
        ('retirado', 'Retirado'),
        ('aprobado', 'Aprobado'),
        ('reprobado', 'Reprobado'),
    ])
    nota = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)

    class Meta:
        ordering = ['-fecha']
        unique_together = ("estudiante", "curso")

    def __str__(self):
        return f"{self.estudiante} ↔ {self.curso} ({self.estado})"