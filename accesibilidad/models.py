from django.db import models

class EvaluacionAccesibilidad(models.Model):
    titulo = models.CharField(max_length=100, default="Auditoría General", verbose_name="Título de la Evaluación")
    fecha = models.DateTimeField(auto_now_add=True)

    # --- CRITERIOS DE ACCESO (Normativa ISO/INEN) ---
    tiene_rampa = models.BooleanField(default=False, verbose_name="¿Rampa de acceso en entrada principal?")
    ancho_puertas = models.BooleanField(default=False, verbose_name="¿Puertas con ancho mín. 90cm?")
    parqueadero_reservado = models.BooleanField(default=False, verbose_name="¿Parqueadero reservado señalizado?")
    
    # --- CRITERIOS DE CIRCULACIÓN ---
    pasamanos = models.BooleanField(default=False, verbose_name="¿Pasamanos a doble altura?")
    piso_antideslizante = models.BooleanField(default=False, verbose_name="¿Pisos antideslizantes y nivelados?")
    ascensor = models.BooleanField(default=False, verbose_name="¿Ascensor funcional (si aplica)?")
    
    # --- CRITERIOS DE SERVICIOS ---
    bano_adaptado = models.BooleanField(default=False, verbose_name="¿Baño adaptado con barras de apoyo?")
    senaletica_braille = models.BooleanField(default=False, verbose_name="¿Señalética táctil/Braille?")

    def calcular_porcentaje(self):
        # Lista de campos evaluados
        campos = [
            self.tiene_rampa, self.ancho_puertas, self.parqueadero_reservado,
            self.pasamanos, self.piso_antideslizante, self.ascensor,
            self.bano_adaptado, self.senaletica_braille
        ]
        cumplidos = sum(campos) # Cuenta cuántos son Verdaderos
        total = len(campos)
        return round((cumplidos / total) * 100, 1)

    def __str__(self):
        return f"{self.titulo} - Cumplimiento: {self.calcular_porcentaje()}%"