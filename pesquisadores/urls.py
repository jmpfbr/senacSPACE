from django.urls import path
from pesquisadores.views import index

urlpatterns = [
    path('', index, name='pesquisadores')
]