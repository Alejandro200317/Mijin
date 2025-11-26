from django.shortcuts import render
# Importamos los modelos propios
from .models import Estudiante, Profesor, Curso, Calificacion
# Importamos modelos de las OTRAS apps para mostrar en el Dashboard
from inventario.models import Equipo
from accesibilidad.models import EvaluacionAccesibilidad
# Importamos la utilidad de PDF
from config.utils import render_to_pdf

# --- ESTA ES LA FUNCIÓN QUE TE FALTABA ---
def pagina_principal(request):
    # Recopilamos datos para mostrar en los cuadritos del dashboard
    context = {
        'total_estudiantes': Estudiante.objects.count(),
        'total_profes': Profesor.objects.count(),
        'total_cursos': Curso.objects.count(),
        # Traemos los últimos 5 equipos registrados
        'equipos_recientes': Equipo.objects.all().order_by('-id')[:5],
        # Traemos la última auditoría de accesibilidad
        'auditoria': EvaluacionAccesibilidad.objects.last(),
    }
    return render(request, 'dashboard.html', context)

# --- Función para el reporte PDF ---
def reporte_notas_pdf(request):
    notas = Calificacion.objects.all().order_by('estudiante__curso')
    return render_to_pdf('pdf_notas.html', {'notas': notas})