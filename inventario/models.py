from django.db import models

class Equipo(models.Model):
    ESTADOS = [('OP', 'Operativo'), ('MANT', 'En Mantenimiento'), ('BJ', 'De Baja')]
    
    # Ficha Técnica
    codigo_interno = models.CharField(max_length=50, unique=True, help_text="Ej: LAB-PC-01")
    nombre = models.CharField(max_length=100, verbose_name="Nombre del Equipo")
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    serial = models.CharField(max_length=100, unique=True)
    procesador = models.CharField(max_length=50, blank=True)
    ram = models.CharField(max_length=20, blank=True)
    disco_duro = models.CharField(max_length=50, blank=True)
    fecha_adquisicion = models.DateField(null=True, blank=True)
    estado = models.CharField(max_length=4, choices=ESTADOS, default='OP')

    def __str__(self):
        return f"{self.nombre} ({self.codigo_interno})"

class Mantenimiento(models.Model):
    equipo = models.ForeignKey(Equipo, on_delete=models.CASCADE, related_name='mantenimientos')
    fecha = models.DateTimeField(auto_now_add=True)
    
    # Datos del Responsable
    tecnico_nombre = models.CharField(max_length=100, verbose_name="Nombre del Técnico")
    tecnico_cargo = models.CharField(max_length=100, verbose_name="Cargo del Técnico")
    
    # Detalles del Servicio
    tipo_mantenimiento = models.CharField(max_length=20, choices=[('PREV', 'Preventivo'), ('CORR', 'Correctivo')])
    acciones_realizadas = models.TextField()
    inconvenientes = models.TextField(verbose_name="Inconvenientes encontrados", blank=True, help_text="Registrar problemas o piezas faltantes")
    proximo_mantenimiento = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Mant. {self.tipo_mantenimiento} - {self.equipo.codigo_interno}"