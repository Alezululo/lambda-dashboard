from rest_framework import serializers
from .models import Proyecto, Actividad, Indicador, Reporte


class ProyectoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Proyecto
        fields = '__all__'

    def validate_avance(self, value):
        if value < 0 or value > 100:
            raise serializers.ValidationError(
                'El avance debe estar entre 0 y 100.'
            )
        return value

    def validate_presupuesto(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                'El presupuesto debe ser mayor a cero.'
            )
        return value

    def validate(self, data):
        fecha_inicio = data.get('fecha_inicio')
        fecha_fin = data.get('fecha_fin')

        if fecha_fin and fecha_inicio and fecha_fin < fecha_inicio:
            raise serializers.ValidationError(
                'La fecha de finalización no puede ser menor que la fecha de inicio.'
            )

        return data


class ActividadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actividad
        fields = '__all__'

    def validate_porcentaje_avance(self, value):
        if value < 0 or value > 100:
            raise serializers.ValidationError(
                'El porcentaje de avance debe estar entre 0 y 100.'
            )
        return value

    def validate(self, data):
        fecha_inicio = data.get('fecha_inicio')
        fecha_fin = data.get('fecha_fin')

        if fecha_fin and fecha_inicio and fecha_fin < fecha_inicio:
            raise serializers.ValidationError(
                'La fecha de finalización no puede ser menor que la fecha de inicio.'
            )

        return data


class IndicadorSerializer(serializers.ModelSerializer):
    es_critico = serializers.BooleanField(read_only=True)

    class Meta:
        model = Indicador
        fields = '__all__'

    def validate_valor(self, value):
        if value < 0:
            raise serializers.ValidationError(
                'El valor del indicador no puede ser negativo.'
            )
        return value

    def validate_umbral(self, value):
        if value < 0:
            raise serializers.ValidationError(
                'El umbral no puede ser negativo.'
            )
        return value


class ReporteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reporte
        fields = '__all__'