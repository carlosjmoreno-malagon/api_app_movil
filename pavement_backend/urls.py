# pavement_backend/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    # Le dice a Django que cualquier URL que empiece con 'api/' debe ser manejada
    # por nuestra 'api_app'.
    path('api/', include('api_app.urls')),
]

# Esto es necesario para que Django sirva los archivos de media (fotos) en modo DEBUG
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)