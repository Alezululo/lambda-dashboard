from rest_framework.routers import DefaultRouter

from .views import (
    ProyectoViewSet,
    ActividadViewSet,
    IndicadorViewSet,
    ReporteViewSet,
)

router = DefaultRouter()
router.register('proyectos', ProyectoViewSet)
router.register('actividades', ActividadViewSet)
router.register('indicadores', IndicadorViewSet)
router.register('reportes', ReporteViewSet)

urlpatterns = router.urls