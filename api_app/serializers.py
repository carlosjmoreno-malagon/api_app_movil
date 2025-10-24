# api_app/serializers.py
from rest_framework import serializers
from .models import Group, PathologyRecord

class PathologyRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = PathologyRecord
        fields = '__all__' # Incluye todos los campos del modelo

class GroupSerializer(serializers.ModelSerializer):
    # Opcional: Anida los registros dentro de cada grupo al solicitar la lista de grupos.
    # Es útil, pero puede hacer la respuesta más pesada si hay muchos registros.
    records = PathologyRecordSerializer(many=True, read_only=True)

    class Meta:
        model = Group
        fields = ['id', 'name', 'created_at', 'records']