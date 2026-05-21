from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (
    ProyectoViewSet,
    ActividadViewSet,
    IndicadorViewSet,
    ReporteViewSet,
    dashboard_resumen,
)

router = DefaultRouter()
router.register('proyectos', ProyectoViewSet)
router.register('actividades', ActividadViewSet)
router.register('indicadores', IndicadorViewSet)
router.register('reportes', ReporteViewSet)

urlpatterns = [
    path('dashboard/resumen/', dashboard_resumen, name='dashboard-resumen'),
]

urlpatterns += router.urls