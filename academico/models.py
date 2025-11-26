from django.db import models

class Institucion(models.Model):
    nombre = models.CharField(max_length=200)
    direccion = models.CharField(max_length=300)
    telefono = models.CharField(max_length=20)
    rector = models.CharField(max_length=100)

    def __str__(self): return self.nombre
    class Meta: verbose_name_plural = "Datos Institucionales"

class Curso(models.Model):
    nombre = models.CharField(max_length=50, help_text="Ej: 3ro Bachillerato")
    paralelo = models.CharField(max_length=10, help_text="Ej: A")
    def __str__(self): return f"{self.nombre} '{self.paralelo}'"

class Materia(models.Model):
    nombre = models.CharField(max_length=100)
    def __str__(self): return self.nombre

class Profesor(models.Model):
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    materias = models.ManyToManyField(Materia)
    def __str__(self): return f"{self.apellidos} {self.nombres}"

class Estudiante(models.Model):
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    def __str__(self): return f"{self.apellidos} {self.nombres}"

class Calificacion(models.Model):
    estudiante = models.ForeignKey(Estudiante, on_delete=models.CASCADE)
    materia = models.ForeignKey(Materia, on_delete=models.CASCADE)
    nota_1 = models.DecimalField(max_digits=4, decimal_places=2, verbose_name="Nota Parcial 1")
    nota_2 = models.DecimalField(max_digits=4, decimal_places=2, verbose_name="Nota Parcial 2")
    
    @property
    def promedio(self):
        return (self.nota_1 + self.nota_2) / 2

    def __str__(self): return f"{self.estudiante} - {self.materia}"
    class Meta: verbose_name_plural = "Registro de Calificaciones"