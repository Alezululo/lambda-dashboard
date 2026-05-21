from django.db import models
from django.db.models import Avg
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Proyecto, Actividad, Indicador, Reporte
from .serializers import (
    ProyectoSerializer,
    ActividadSerializer,
    IndicadorSerializer,
    ReporteSerializer,
)


class ProyectoViewSet(viewsets.ModelViewSet):
    queryset = Proyecto.objects.all()
    serializer_class = ProyectoSerializer
    filterset_fields = ['estado']
    search_fields = ['nombre', 'descripcion']
    ordering_fields = ['nombre', 'fecha_inicio', 'avance', 'presupuesto', 'creado_en']

    @action(detail=True, methods=['get'])
    def rendimiento(self, request, pk=None):
        proyecto = self.get_object()

        promedio_actividades = proyecto.actividades.aggregate(
            promedio=Avg('porcentaje_avance')
        )['promedio']

        data = {
            'proyecto': proyecto.nombre,
            'avance_proyecto': proyecto.avance,
            'promedio_actividades': promedio_actividades or 0,
            'total_actividades': proyecto.actividades.count(),
            'total_indicadores': proyecto.indicadores.count(),
            'indicadores_criticos': proyecto.indicadores.filter(
                valor__lt=models.F('umbral')
            ).count(),
        }

        return Response(data)


class ActividadViewSet(viewsets.ModelViewSet):
    queryset = Actividad.objects.select_related('proyecto').all()
    serializer_class = ActividadSerializer
    filterset_fields = ['estado', 'proyecto']
    search_fields = ['nombre', 'responsable']
    ordering_fields = ['fecha_inicio', 'porcentaje_avance', 'estado']


class IndicadorViewSet(viewsets.ModelViewSet):
    queryset = Indicador.objects.select_related('proyecto').all()
    serializer_class = IndicadorSerializer
    filterset_fields = ['tipo', 'proyecto']
    search_fields = ['nombre']
    ordering_fields = ['fecha_medicion', 'valor', 'umbral']


class ReporteViewSet(viewsets.ModelViewSet):
    queryset = Reporte.objects.select_related('proyecto').all()
    serializer_class = ReporteSerializer
    filterset_fields = ['tipo', 'proyecto']
    search_fields = ['titulo', 'resumen']
    ordering_fields = ['fecha_generacion', 'tipo']