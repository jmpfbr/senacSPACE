from django.urls import path
from clientes.views import index

urlpatterns = [
    path('', index , name='clientes')
]