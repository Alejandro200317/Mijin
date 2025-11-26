from django.contrib import admin
from .models import Institucion, Curso, Materia, Profesor, Estudiante, Calificacion

admin.site.register(Institucion)
admin.site.register(Curso)
admin.site.register(Materia)
admin.site.register(Profesor)
admin.site.register(Estudiante)

@admin.register(Calificacion)
class CalificacionAdmin(admin.ModelAdmin):
    list_filter = ('estudiante__curso', 'materia')
    list_display = ('estudiante', 'materia', 'promedio')