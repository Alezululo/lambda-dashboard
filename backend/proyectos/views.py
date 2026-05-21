from django.db import models
from django.db.models import Avg
from rest_framework import viewsets
from rest_framework.decorators import action, api_view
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


@api_view(['GET'])
def dashboard_resumen(request):
    total_proyectos_activos = Proyecto.objects.filter(
        estado='activo'
    ).count()

    promedio_avance = Proyecto.objects.aggregate(
        promedio=Avg('avance')
    )['promedio'] or 0

    top_proyectos = Proyecto.objects.order_by('-avance')[:5]

    indicadores_criticos = Indicador.objects.select_related(
        'proyecto'
    ).filter(
        valor__lt=models.F('umbral')
    )

    data = {
        'total_proyectos_activos': total_proyectos_activos,
        'promedio_avance': promedio_avance,
        'top_proyectos': [
            {
                'id': proyecto.id,
                'nombre': proyecto.nombre,
                'avance': proyecto.avance,
                'estado': proyecto.estado,
            }
            for proyecto in top_proyectos
        ],
        'indicadores_criticos': [
            {
                'id': indicador.id,
                'nombre': indicador.nombre,
                'tipo': indicador.tipo,
                'valor': indicador.valor,
                'umbral': indicador.umbral,
                'unidad': indicador.unidad,
                'proyecto': indicador.proyecto.nombre,
            }
            for indicador in indicadores_criticos
        ],
    }

    return Response(data)