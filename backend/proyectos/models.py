from django.db import models


class Proyecto(models.Model):
    ESTADOS = [
        ('planeado', 'Planeado'),
        ('activo', 'Activo'),
        ('pausado', 'Pausado'),
        ('finalizado', 'Finalizado'),
        ('cancelado', 'Cancelado'),
    ]

    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField(null=True, blank=True)
    presupuesto = models.DecimalField(max_digits=14, decimal_places=2)
    avance = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='planeado')
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-creado_en']
        indexes = [
            models.Index(fields=['estado']),
            models.Index(fields=['fecha_inicio']),
        ]

    def __str__(self):
        return self.nombre


class Actividad(models.Model):
    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('en_progreso', 'En progreso'),
        ('completada', 'Completada'),
        ('bloqueada', 'Bloqueada'),
    ]

    proyecto = models.ForeignKey(
        Proyecto,
        on_delete=models.CASCADE,
        related_name='actividades'
    )
    nombre = models.CharField(max_length=200)
    responsable = models.CharField(max_length=120, blank=True)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField(null=True, blank=True)
    porcentaje_avance = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='pendiente')
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['fecha_inicio']
        indexes = [
            models.Index(fields=['estado']),
            models.Index(fields=['proyecto', 'estado']),
        ]

    def __str__(self):
        return f'{self.nombre} - {self.proyecto.nombre}'


class Indicador(models.Model):
    TIPOS = [
        ('avance', 'Avance'),
        ('costo', 'Costo'),
        ('calidad', 'Calidad'),
        ('riesgo', 'Riesgo'),
        ('tiempo', 'Tiempo'),
    ]

    proyecto = models.ForeignKey(
        Proyecto,
        on_delete=models.CASCADE,
        related_name='indicadores'
    )
    nombre = models.CharField(max_length=150)
    tipo = models.CharField(max_length=20, choices=TIPOS)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    umbral = models.DecimalField(max_digits=10, decimal_places=2)
    unidad = models.CharField(max_length=30, blank=True)
    fecha_medicion = models.DateField()
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-fecha_medicion']
        indexes = [
            models.Index(fields=['tipo']),
            models.Index(fields=['proyecto', 'tipo']),
        ]

    @property
    def es_critico(self):
        return self.valor < self.umbral

    def __str__(self):
        return f'{self.nombre} - {self.valor}{self.unidad}'


class Reporte(models.Model):
    TIPOS = [
        ('semanal', 'Semanal'),
        ('mensual', 'Mensual'),
        ('ejecutivo', 'Ejecutivo'),
        ('financiero', 'Financiero'),
    ]

    proyecto = models.ForeignKey(
        Proyecto,
        on_delete=models.CASCADE,
        related_name='reportes'
    )
    titulo = models.CharField(max_length=200)
    tipo = models.CharField(max_length=20, choices=TIPOS)
    resumen = models.TextField()
    fecha_generacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-fecha_generacion']
        indexes = [
            models.Index(fields=['tipo']),
            models.Index(fields=['proyecto', 'tipo']),
        ]

    def __str__(self):
        return self.titulo