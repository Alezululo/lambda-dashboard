from django.contrib import admin
from .models import Proyecto, Actividad, Indicador, Reporte

admin.site.register(Proyecto)
admin.site.register(Actividad)
admin.site.register(Indicador)
admin.site.register(Reporte)