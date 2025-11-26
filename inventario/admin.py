from django.contrib import admin
from .models import Equipo, Mantenimiento

class MantenimientoInline(admin.TabularInline):
    model = Mantenimiento
    extra = 0 # Para que no salgan filas vacías

@admin.register(Equipo)
class EquipoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'codigo_interno', 'estado')
    inlines = [MantenimientoInline] # Esto permite agregar mantenimientos DENTRO del equipo