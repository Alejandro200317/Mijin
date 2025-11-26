from django.shortcuts import render
from .models import Mantenimiento
from config.utils import render_to_pdf  # Ojo al nombre de tu carpeta principal

def reporte_mantenimientos_pdf(request):
    # Traemos todos los mantenimientos
    mantenimientos = Mantenimiento.objects.all().order_by('-fecha')
    return render_to_pdf('pdf_mantenimientos.html', {'mantenimientos': mantenimientos})