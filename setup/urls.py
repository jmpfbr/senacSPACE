from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

import pesquisadores.urls

urlpatterns = [
    path('', include('galeria.urls')),
    path('pesquisadores/', include('pesquisadores.urls')),
    path('admin/', admin.site.urls),
    path('produtos/', include('produtos.urls')),
    path('clientes/', include('clientes.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
