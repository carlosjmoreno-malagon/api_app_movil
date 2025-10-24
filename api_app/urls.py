# api_app/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import GroupViewSet, PathologyRecordViewSet

# El router se encarga de generar automáticamente las URLs para nuestro ViewSet
# Ej: /groups/, /groups/<id>/, etc.
router = DefaultRouter()
router.register(r'groups', GroupViewSet)
router.register(r'records', PathologyRecordViewSet)

urlpatterns = [
    path('', include(router.urls)),
]