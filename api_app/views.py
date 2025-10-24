# api_app/views.py
from rest_framework import viewsets
from .models import Group, PathologyRecord
from .serializers import GroupSerializer, PathologyRecordSerializer

class GroupViewSet(viewsets.ModelViewSet):
    """
    API endpoint que permite ver y editar grupos.
    """
    queryset = Group.objects.all().order_by('-created_at')
    serializer_class = GroupSerializer

class PathologyRecordViewSet(viewsets.ModelViewSet):
    """
    API endpoint que permite ver y editar registros de patologías.
    """
    queryset = PathologyRecord.objects.all().order_by('-timestamp')
    serializer_class = PathologyRecordSerializer