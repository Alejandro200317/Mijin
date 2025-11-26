from django.contrib import admin
from .models import EvaluacionAccesibilidad

@admin.register(EvaluacionAccesibilidad)
class EvaluacionAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'fecha', 'calcular_porcentaje')